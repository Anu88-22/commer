from celery import shared_task
from .models import PriceHistory
from ml_services.pricing_model import pricing_model


@shared_task
def retrain_pricing_model():
    """
    Retrain pricing model using historical data
    """
    training_data = []
    for record in PriceHistory.objects.all()[:5000]:
        training_data.append({
            'base_price': float(record.base_price),
            'cost_price': float(record.base_price) * 0.7,  # Approximation
            'stock_level': record.stock_level,
            'demand_factor': record.demand_factor,
            'customer_segment': record.customer_segment,
            'quantity': record.quantity,
            'seasonality_factor': record.seasonality_factor,
            'final_price': float(record.final_price),
            'was_purchased': record.was_purchased,
        })
    if training_data:
        pricing_model.train_model(training_data)
    return len(training_data)


