# Animal Detection Using OpenCV and Deep Learning

A Django-based web application that uses deep learning models to detect and classify animals (Human, Domestic Animal, Wild Animal) from images and live webcam feeds.

## 🚀 Features

- **User Authentication System**
  - User registration with profile upload
  - OTP verification via email/phone
  - Secure login/logout
  - User profile management

- **Animal Detection**
  - Image upload for animal classification
  - Real-time webcam feed with live detection
  - Classification into: Human, Domestic Animal, Wild Animal
  - Powered by TensorFlow/Keras deep learning models

- **User Interface**
  - Responsive design
  - Modern and intuitive interface
  - Real-time detection visualization

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Webcam (for live feed feature)
- Git (for cloning the repository)

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd "HV 102 -  Animal Detection Using OpnCV and Deep Learning"
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Note:** TensorFlow installation may take several minutes as it's a large package.

### 4. Database Setup

```bash
# Run migrations
python manage.py migrate

# Create superuser (optional, for admin panel)
python manage.py createsuperuser
```

### 5. Model Files

Ensure the model file exists at:
```
wind animal class/wind animal class/wild_model.h5
```

The model should be trained and ready for inference.

## 🎯 Usage

### Start the Development Server

```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

### Access the Application

- **Home Page:** http://127.0.0.1:8000/
- **Login:** http://127.0.0.1:8000/login/
- **Register:** http://127.0.0.1:8000/register/
- **Dashboard:** http://127.0.0.1:8000/user/dashboard/
- **Live Feed:** http://127.0.0.1:8000/live-dashboard/
- **Profile:** http://127.0.0.1:8000/user/profile/
- **Contact:** http://127.0.0.1:8000/contact/
- **Admin Panel:** http://127.0.0.1:8000/admin/

## 📁 Project Structure

```
.
├── animal_detection/          # Django project settings
│   ├── settings.py           # Project configuration
│   ├── urls.py               # URL routing
│   └── wsgi.py               # WSGI configuration
├── userapp/                   # Main application
│   ├── models.py             # User model
│   ├── views.py              # View functions
│   └── migrations/           # Database migrations
├── assets/                    # Static files and templates
│   ├── static/               # CSS, JS, images
│   └── templates/            # HTML templates
├── media/                     # User uploaded files
├── wind animal class/         # Deep learning models
│   └── wind animal class/
│       └── wild_model.h5     # Trained model
├── requirements.txt          # Python dependencies
└── manage.py                 # Django management script
```

## 🔧 Configuration

### Settings

The main configuration is in `animal_detection/settings.py`. Key settings:

- `DEBUG = True` (set to `False` in production)
- `ALLOWED_HOSTS = []` (add your domain in production)
- Database: SQLite (default, can be changed to PostgreSQL/MySQL)

### Model Configuration

The model path is configured in `userapp/views.py`:
```python
model_path = os.path.join(BASE_DIR, 'wind animal class', 'wind animal class', 'wild_model.h5')
```

## 🐛 Troubleshooting

### ModuleNotFoundError: No module named 'django'
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt` again

### Model file not found
- Verify the model exists at: `wind animal class/wind animal class/wild_model.h5`
- Check file permissions

### TensorFlow installation fails
- Try: `pip install tensorflow>=2.16.0`
- On Apple Silicon (M1/M2): Consider using `tensorflow-macos`

### Webcam not working
- Check camera permissions in system settings
- Verify camera is not being used by another application
- The live feed uses `cv2.VideoCapture(0)` - adjust index if needed

### Database errors
- Run `python manage.py migrate` to apply migrations
- Delete `db.sqlite3` and run migrations again if needed

## 🔒 Security Notes

⚠️ **Important for Production:**

1. Change `SECRET_KEY` in `settings.py`
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS`
4. Use environment variables for sensitive data
5. Implement proper password hashing (currently using plain text)
6. Use HTTPS in production
7. Configure proper email settings for OTP

## 📝 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Home page |
| `/login/` | GET/POST | User login |
| `/register/` | GET/POST | User registration |
| `/user/otp/` | GET/POST | OTP verification |
| `/user/dashboard/` | GET/POST | Image upload and detection |
| `/user/profile/` | GET/POST | User profile management |
| `/user/logout/` | GET | User logout |
| `/live-dashboard/` | GET | Live webcam feed page |
| `/live-feed/` | GET | Webcam video stream |
| `/contact/` | GET | Contact page |
| `/about/` | GET | About page |

## 🧪 Testing

To test the application:

1. Register a new user
2. Verify OTP
3. Login
4. Upload an image in dashboard
5. Check live feed (requires webcam)

## 📦 Dependencies

Key dependencies:
- Django 5.0.4
- TensorFlow >=2.16.0
- OpenCV (opencv-python) 4.9.0.80
- NumPy 1.26.4
- Pillow 10.3.0

See `requirements.txt` for complete list.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is for educational purposes.

## 👤 Author

Mohit Reddy
- Email: mohitreddy1302@gmail.com
- Phone: 7815940693
- Location: L.B Nagar, Hyderabad, Telangana 500074

## 🙏 Acknowledgments

- Django framework
- TensorFlow/Keras for deep learning
- OpenCV for computer vision
- All contributors and open-source libraries used

## 📞 Support

For issues or questions:
- Email: mohitreddy1302@gmail.com
- Phone: 7815940693
- Office Hours: Mon to Fri 9am to 6pm

---

**Note:** This is a development version. For production deployment, ensure proper security configurations and use a production-ready web server like Gunicorn with Nginx.

