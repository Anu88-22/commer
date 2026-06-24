from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from datetime import timedelta
from .models import NegotiationSession, NegotiationMessage, NegotiationStrategy
from .serializers import (
    NegotiationSessionSerializer, NegotiationMessageSerializer,
    NegotiationCreateSerializer, NegotiationOfferSerializer
)
from ml_services.negotiation_agent import negotiation_agent
from products.models import Product
from pricing.models import DynamicPrice


class NegotiationSessionViewSet(viewsets.ModelViewSet):
    """Negotiation Session CRUD"""
    serializer_class = NegotiationSessionSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return NegotiationSession.objects.all()
        return NegotiationSession.objects.filter(user=user)
    
    @action(detail=False, methods=['post'])
    def create_session(self, request):
        """Create new negotiation session"""
        serializer = NegotiationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        product_id = serializer.validated_data['product_id']
        quantity = serializer.validated_data.get('quantity', 1)
        initial_offer = serializer.validated_data.get('initial_offer')
        
        try:
            product = Product.objects.get(id=product_id)
            user = request.user
            
            # Get initial price (try dynamic price first, then base price)
            initial_price = product.base_price
            if initial_offer:
                initial_price = initial_offer
            else:
                # Try to get dynamic price
                dynamic_price = DynamicPrice.objects.filter(
                    product=product,
                    user=user,
                    expires_at__gt=timezone.now()
                ).first()
                if dynamic_price:
                    initial_price = dynamic_price.suggested_price
            
            # Create session
            session = NegotiationSession.objects.create(
                user=user,
                product=product,
                initial_price=initial_price,
                current_offer=initial_price,
                quantity=quantity,
                expires_at=timezone.now() + timedelta(hours=24),
            )
            
            # Generate opening message
            user_data = {
                'customer_segment': user.customer_segment,
                'purchase_history_count': user.profile.purchase_history_count if hasattr(user, 'profile') else 0,
                'total_spent': float(user.profile.total_spent) if hasattr(user, 'profile') else 0,
            }
            
            opening_message = negotiation_agent.generate_opening_message(
                product.name, float(initial_price), user_data
            )
            
            # Create opening message
            NegotiationMessage.objects.create(
                session=session,
                sender_type='ai',
                message=opening_message,
            )
            
            return Response(NegotiationSessionSerializer(session).data, status=status.HTTP_201_CREATED)
            
        except Product.DoesNotExist:
            return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @action(detail=True, methods=['post'])
    def submit_offer(self, request, pk=None):
        """Submit customer offer"""
        session = self.get_object()
        
        if session.status != 'active':
            return Response({'error': 'Negotiation session is not active'}, status=status.HTTP_400_BAD_REQUEST)
        
        if session.expires_at < timezone.now():
            session.status = 'expired'
            session.save()
            return Response({'error': 'Negotiation session has expired'}, status=status.HTTP_400_BAD_REQUEST)
        
        serializer = NegotiationOfferSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        customer_offer = serializer.validated_data['offer_price']
        message_text = serializer.validated_data.get('message', '')
        
        # Save customer message
        NegotiationMessage.objects.create(
            session=session,
            sender_type='customer',
            message=message_text or f"I offer {customer_offer}",
            offer_price=customer_offer,
        )
        
        session.customer_offer = customer_offer
        session.save()
        
        # Check if offer should be accepted
        user_data = {
            'customer_segment': session.user.customer_segment,
            'purchase_history_count': session.user.profile.purchase_history_count if hasattr(session.user, 'profile') else 0,
        }
        
        session_data = {
            'initial_price': float(session.initial_price),
            'current_offer': float(session.current_offer),
            'customer_offer': float(customer_offer),
            'min_price': float(session.product.min_price),
        }
        
        evaluation = negotiation_agent.should_accept_offer(customer_offer, session_data, user_data)
        
        if evaluation['should_accept']:
            # Accept offer
            session.status = 'accepted'
            session.final_price = customer_offer
            session.current_offer = customer_offer
            session.save()
            
            NegotiationMessage.objects.create(
                session=session,
                sender_type='ai',
                message=f"Great! I accept your offer of {customer_offer}. Let's proceed with the purchase.",
            )
            
            return Response({
                'status': 'accepted',
                'message': 'Offer accepted',
                'final_price': float(customer_offer),
                'session': NegotiationSessionSerializer(session).data
            })
        else:
            # Generate counter offer
            negotiation_history = [
                {'offer_price': float(msg.offer_price) if msg.offer_price else None}
                for msg in session.messages.all()
            ]
            
            counter_offer_data = negotiation_agent.generate_counter_offer(
                session_data, user_data, negotiation_history
            )
            
            # Update session
            session.current_offer = counter_offer_data['counter_offer']
            session.customer_intent_score = counter_offer_data['intent_score']
            session.negotiation_strategy = counter_offer_data['strategy']
            session.ai_confidence = counter_offer_data['confidence']
            session.save()
            
            # Save AI message
            NegotiationMessage.objects.create(
                session=session,
                sender_type='ai',
                message=counter_offer_data['message'],
                offer_price=counter_offer_data['counter_offer'],
            )
            
            return Response({
                'status': 'counter_offer',
                'counter_offer': float(counter_offer_data['counter_offer']),
                'message': counter_offer_data['message'],
                'session': NegotiationSessionSerializer(session).data
            })
    
    @action(detail=True, methods=['post'])
    def accept_offer(self, request, pk=None):
        """Accept current AI offer"""
        session = self.get_object()
        
        if session.status != 'active':
            return Response({'error': 'Negotiation session is not active'}, status=status.HTTP_400_BAD_REQUEST)
        
        session.status = 'accepted'
        session.final_price = session.current_offer
        session.save()
        
        NegotiationMessage.objects.create(
            session=session,
            sender_type='customer',
            message='I accept the offer',
        )
        
        return Response({
            'status': 'accepted',
            'final_price': float(session.final_price),
            'session': NegotiationSessionSerializer(session).data
        })
    
    @action(detail=True, methods=['post'])
    def reject_offer(self, request, pk=None):
        """Reject negotiation"""
        session = self.get_object()
        session.status = 'rejected'
        session.save()
        
        return Response({'status': 'rejected'})


class NegotiationMessageViewSet(viewsets.ReadOnlyModelViewSet):
    """Negotiation Messages (Read Only)"""
    serializer_class = NegotiationMessageSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        session_id = self.request.query_params.get('session')
        if session_id:
            return NegotiationMessage.objects.filter(session_id=session_id)
        return NegotiationMessage.objects.none()
