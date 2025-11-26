# Deployment Guide

## Pre-Deployment Checklist

### 1. Security Settings

Before deploying to production, update `animal_detection/settings.py`:

```python
# Change SECRET_KEY
SECRET_KEY = os.environ.get('SECRET_KEY')  # Use environment variable

# Set DEBUG to False
DEBUG = False

# Add your domain
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
```

### 2. Environment Variables

Create a `.env` file (DO NOT commit to Git):

```bash
SECRET_KEY=your-generated-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

Generate a new SECRET_KEY:
```python
python manage.py shell
>>> from django.core.management.utils import get_random_secret_key
>>> print(get_random_secret_key())
```

### 3. Database

For production, use PostgreSQL or MySQL instead of SQLite:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 4. Static Files

Collect static files:
```bash
python manage.py collectstatic
```

### 5. Media Files

Ensure media files are served properly (use a CDN or cloud storage for production).

## Deployment Options

### Option 1: Heroku

1. Install Heroku CLI
2. Create `Procfile`:
```
web: gunicorn animal_detection.wsgi --log-file -
```
3. Create `runtime.txt`:
```
python-3.12.7
```
4. Deploy:
```bash
heroku create your-app-name
git push heroku main
```

### Option 2: DigitalOcean / AWS / GCP

1. Set up a server (Ubuntu recommended)
2. Install Python, PostgreSQL, Nginx
3. Use Gunicorn as WSGI server
4. Configure Nginx as reverse proxy
5. Set up SSL with Let's Encrypt

### Option 3: Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.12
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "animal_detection.wsgi", "--bind", "0.0.0.0:8000"]
```

## Production Requirements

Install production dependencies:
```bash
pip install gunicorn psycopg2-binary
```

## Security Best Practices

1. ✅ Use environment variables for secrets
2. ✅ Set DEBUG = False
3. ✅ Use HTTPS (SSL/TLS)
4. ✅ Implement proper password hashing
5. ✅ Use CSRF protection (already enabled)
6. ✅ Set secure cookie flags
7. ✅ Regular security updates
8. ✅ Database backups
9. ✅ Monitor logs
10. ✅ Rate limiting for API endpoints

## Monitoring

- Set up error logging
- Monitor server resources
- Set up alerts for critical issues
- Regular backups

## Backup Strategy

1. Database backups (daily)
2. Media files backup
3. Model files backup
4. Configuration backup

---

**Note:** This is a basic deployment guide. Adjust based on your specific hosting provider and requirements.

