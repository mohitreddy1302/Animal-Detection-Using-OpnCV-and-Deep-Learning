from django.shortcuts import render,redirect
from django.http import JsonResponse
import random
from django.conf import settings
from django.core.files.storage import default_storage
import os
from django.core.mail import send_mail
from django.utils.datastructures import MultiValueDictKeyError
from userapp.models import User
from django.contrib import messages
import urllib.request
import urllib.parse
from django.contrib.auth import logout
from django.http import HttpResponse
import cv2
import numpy as np
import pyttsx3




def user_logout(request):
    logout(request)
    messages.info(request,"Logout Successfully ")
    return redirect('login')
# Create your views here.




def generate_otp(length=4):
    otp = ''.join(random.choices('0123456789', k=length))
    return otp


def index(request):
    return render(request,"index.html")


def about(request):
    return render(request,"about.html")


def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = User.objects.get(user_email=email)   
            if user.user_password == password:
                # Check if OTP is verified
                if user.otp_status != 'Verified':
                    messages.error(request, 'Please verify your OTP first')
                    request.session['user_id_register'] = user.user_id
                    return redirect('otp')
                print(f"User ID set in session: {user.user_id}")
    
                request.session['user_id_login'] = user.user_id
                messages.success(request, 'Login successful!')
                return redirect('dashboard')
                
            else:
                messages.error(request, 'Incorrect Password')
                return redirect('login')
        except User.DoesNotExist:
            messages.error(request, 'Invalid Login Details')
            return redirect('login')
    return render(request,"login.html")




def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        location = request.POST.get('address')
        profile = request.FILES.get('profile')
        try:
            User.objects.get(user_email = email)
            messages.info(request, 'Email Already Exists!')
            return redirect('register')
        except:
            otp = generate_otp()
            user = User.objects.create(user_name=name, user_email=email, user_phone=phone, user_profile=profile, user_password=password, user_location=location,otp=otp)
            print(user)
            request.session['user_id_register'] = user.user_id
       
            messages.success(request, 'Otp sent to mail and Phonenumber !')
            return redirect('otp')
    return render(request,"register.html")



def profile(request):
    user_id  = request.session.get('user_id_login')
    if not user_id:
        messages.error(request, 'Please login first')
        return redirect('login')
    try:
        user = User.objects.get(user_id=user_id)
    except User.DoesNotExist:
        messages.error(request, 'User not found')
        return redirect('login')
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        try:
            profile = request.FILES['profile']
            user.user_profile = profile
        except MultiValueDictKeyError:
            profile = user.user_profile
        password = request.POST.get('password')
        location = request.POST.get('location')
        user.user_name = name
        user.user_email = email
        user.user_phone = phone
        user.user_password = password
        user.user_location = location
        user.save()
        messages.success(request , 'updated succesfully!')
        return redirect('profile')
    return render(request,"profile.html",{'i':user})






def otp(request):
    user_id = request.session.get('user_id_register')
    if not user_id:
        messages.error(request, 'Please register first')
        return redirect('register')
    try:
        user = User.objects.get(user_id=user_id)
    except User.DoesNotExist:
        messages.error(request, 'User not found')
        return redirect('register')
    print(f"User ID retrieved from session: {user_id}")
    print(user)
    if request.method == "POST":
        otp_entered = request.POST.get('otp')
        print(otp_entered,"otp enterd")
        print(user_id)
        if not otp_entered:
            messages.error(request, 'Please enter the OTP')
            print("OTP not entered")
            return redirect('otp')
        try:
            user = User.objects.get(user_id=user_id)
            if str(user.otp) == otp_entered:
                user.otp_status = 'Verified'
                user.save()
                # user_id = request.session['user_id']
                messages.success(request, 'OTP verification successful!')
                return redirect('login')
            else:
                messages.error(request, 'Invalid OTP entered')
                print("Invalid OTP entered")
                return redirect('otp')
        except User.DoesNotExist:
            messages.error(request, 'Invalid user')
            print("Invalid user")
            return redirect('register')
    return render(request,"otp.html")







def contact(request):
    return render(request,"contact.html")



from django.shortcuts import render
from django.core.files.storage import default_storage
from django.conf import settings
from tensorflow.keras.models import load_model
from tensorflow.keras.utils import load_img
from tensorflow.keras.applications.inception_v3 import preprocess_input
import os

# Load the model once when the server starts
BASE_DIR = settings.BASE_DIR
model_path = os.path.join(BASE_DIR, 'wind animal class', 'wind animal class', 'wild_model.h5')
model = load_model(model_path)

# Class dictionary mapping indices to class labels
class_dict = {
    0: 'Human',
    1: 'Domestic Animal',
    2: 'Wild Animal'
}

def dashboard(request):
    user_id = request.session.get('user_id_login')
    if not user_id:
        messages.error(request, 'Please login first')
        return redirect('login')
    
    processed_image_url = None
    prediction_result = None
    
    if request.method == 'POST' and request.FILES.get('imageUpload'):
        # Get the uploaded image
        uploaded_file = request.FILES['imageUpload']
        
        # Save the uploaded file to default storage and get the file name
        file_name = default_storage.save(uploaded_file.name, uploaded_file)
        
        # Get the full file path using the default storage system
        file_path = default_storage.path(file_name)

        # Process the image for prediction
        image = load_img(file_path, target_size=(224, 224))  # Resize the image
        img = np.array(image)
        img = preprocess_input(img)  # Preprocess the image (for InceptionV3 model)
        img = img.reshape(1, 224, 224, 3)  # Reshape to the format expected by the model

        # Predict the class
        prediction = model.predict(img, verbose=0)

        # Get the predicted class index
        predicted_class_index = np.argmax(prediction)

        # Get the corresponding class label
        predicted_class_label = class_dict[predicted_class_index]

        # Store prediction result
        prediction_result = predicted_class_label
        
        # Optionally, you can store the URL of the uploaded image for display
        processed_image_url = default_storage.url(file_name)

    return render(request, "user-dashboard.html", {
        'processed_image_url': processed_image_url,
        'prediction_result': prediction_result
    })




from django.http import StreamingHttpResponse

# Model and class_dict are already loaded above, no need to reload

def gen_frames():
    # Access the webcam
    camera = cv2.VideoCapture(0)
    while True:
        success, frame = camera.read()
        if not success:
            break
        else:
            # Preprocessing for the model
            resized_frame = cv2.resize(frame, (224, 224))
            img_array = np.expand_dims(resized_frame, axis=0)
            img_array = preprocess_input(img_array)

            # Predict using the model
            prediction = model.predict(img_array, verbose=0)
            predicted_class_index = np.argmax(prediction)
            label = class_dict[predicted_class_index]

            # Add label to the frame
            cv2.putText(frame, label, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            # Convert the frame to JPEG
            _, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()

            # Yield the frame
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

def live_feed(request):
    return StreamingHttpResponse(gen_frames(), content_type='multipart/x-mixed-replace; boundary=frame')

def live_dashboard(request):
    return render(request, 'live-dashboard.html')
