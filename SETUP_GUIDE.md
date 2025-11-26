# Animal Detection Project - Setup Guide

## Step-by-Step Setup Instructions

### 1. Create and Activate Virtual Environment (Recommended)

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
# venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

**Note:** TensorFlow is a large package and may take several minutes to install.

### 3. Run Database Migrations

```bash
python manage.py migrate
```

This will create the necessary database tables for your User model.

### 4. Create a Superuser (Optional - for Django admin)

```bash
python manage.py createsuperuser
```

### 5. Start the Development Server

```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

### 6. Access the Application

- **Home Page:** http://127.0.0.1:8000/
- **Login:** http://127.0.0.1:8000/login/
- **Register:** http://127.0.0.1:8000/register/
- **Dashboard:** http://127.0.0.1:8000/user/dashboard/
- **Live Feed:** http://127.0.0.1:8000/live-dashboard/
- **Admin Panel:** http://127.0.0.1:8000/admin/

## Troubleshooting

### If you get "ModuleNotFoundError: No module named 'django'"
- Make sure your virtual environment is activated
- Run `pip install -r requirements.txt` again

### If you get errors about the model file
- Verify the model exists at: `wind animal class/wind animal class/wild_model.h5`
- The path has been fixed to work cross-platform

### If TensorFlow installation fails
- Try installing TensorFlow separately: `pip install tensorflow==2.15.0`
- On Apple Silicon (M1/M2), you might need: `pip install tensorflow-macos`

### If webcam doesn't work
- Make sure your camera permissions are enabled
- The live feed uses `cv2.VideoCapture(0)` - adjust the index if needed

## Project Features

- ✅ User registration and login
- ✅ OTP verification
- ✅ Image upload for animal detection
- ✅ Live webcam feed with real-time detection
- ✅ Profile management
- ✅ Classification: Human, Domestic Animal, Wild Animal

