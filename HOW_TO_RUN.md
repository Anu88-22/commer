# 🚀 How to Run the E-commerce Project

## ✅ Quick Start (3 Steps)

### Step 1: Open PowerShell in Project Folder
Navigate to: `C:\Users\anua2\OneDrive\Desktop\e comm`

### Step 2: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```
You should see `(venv)` at the start of your prompt.

### Step 3: Run the Server
```powershell
python manage.py runserver
```

## 🌐 Access the Application

Once the server starts, you'll see:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

**Open your browser and go to:**
- **Homepage**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **API**: http://127.0.0.1:8000/api/

## 📝 Alternative: Use the Run Script

**Option 1: Double-click `run.bat`**

**Option 2: Run in PowerShell:**
```powershell
.\run.ps1
```

## ⚠️ Common Issues & Solutions

### Issue: "Module not found"
**Solution:** Make sure virtual environment is activated
```powershell
.\venv\Scripts\Activate.ps1
```

### Issue: "Port already in use"
**Solution:** Use a different port
```powershell
python manage.py runserver 8001
```

### Issue: "No such table"
**Solution:** Run migrations
```powershell
python manage.py migrate
```

### Issue: "Permission denied"
**Solution:** Run PowerShell as Administrator

## 🎯 First Time Setup (If Needed)

If you haven't set up the database yet:
```powershell
# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Run migrations
python manage.py migrate

# Create admin user (optional)
python manage.py createsuperuser

# Start server
python manage.py runserver
```

## ✨ That's It!

The server is now running. Open http://127.0.0.1:8000/ in your browser!


