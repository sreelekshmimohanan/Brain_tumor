from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import redirect
# FILE UPLOAD AND VIEW
from  django.core.files.storage import FileSystemStorage
# SESSION
from django.conf import settings
from .models import *
# ML imports
import os
import tensorflow as tf
from PIL import Image
import numpy as np

def first(request):
    return render(request,'index.html')
def index(request):
    return render(request,'index.html')
def addreg(request):
    if request.method=="POST":
        a=request.POST.get('name')
        b=request.POST.get('phone_number')
        c=request.POST.get('email')
        d=request.POST.get('password')
        e=regtable(name=a,phone_number=b,email=c,password=d)
        e.save()
    return redirect(login) 

def register(request):
    return render(request,'register.html')

def login(request):
    return render(request,'login.html')

def addlogin(request):
    email = request.POST.get('email')
    password = request.POST.get('password')
    if email == 'admin@gmail.com' and password =='admin':
        request.session['admin'] = 'admin'
        return render(request,'index.html')

    elif regtable.objects.filter(email=email,password=password).exists():
            userdetails=regtable.objects.get(email=request.POST['email'], password=password)
            request.session['uid'] = userdetails.id
            return render(request,'index.html')

    else:
        return render(request, 'login.html', {'message':'Invalid Email or Password'})
    



def v_users(request):
    user=regtable.objects.all()
    return render(request,'viewusers.html',{'result':user})





def profile(request):
    uid = request.session.get('uid')
    if not uid:
        return redirect(login)
    try:
        user = regtable.objects.get(id=uid)
    except regtable.DoesNotExist:
        return redirect(login)
    return render(request, 'profile.html', {'user': user})

def logout(request):
    session_keys=list(request.session.keys())
    for key in session_keys:
        del request.session[key]
    return redirect(first)

# Upload
def upload(request):
    uid = request.session.get('uid')
    if not uid:
        return redirect(login)
    return render(request, 'upload.html')

def addupload(request):
    uid = request.session.get('uid')
    if not uid:
        return redirect(login)
    if request.method == "POST":
        file = request.FILES.get('uploadfile')
        if not file:
            return render(request, 'upload.html', { 'message': 'Please select a file to upload.' })
        try:
            user = regtable.objects.get(id=uid)
        except regtable.DoesNotExist:
            return redirect(login)
        # Save via model FileField (stores to MEDIA_ROOT/uploads/)
        record = uploadtable(uid=user, uploadfile=file, result='Pending')
        record.save()
        
        # Load model and predict
        model_path = os.path.join(settings.BASE_DIR, 'ML', 'xception_model.h5')
        model = tf.keras.models.load_model(model_path)
        
        img = Image.open(record.uploadfile.path)
        resized_img = img.resize((299, 299))
        img_array = np.asarray(resized_img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = img_array / 255.0
        predictions = model.predict(img_array)
        classes = ['glioma', 'meningioma', 'notumor', 'pituitary']
        predicted_class = classes[np.argmax(predictions[0])]
        
        record.result = predicted_class
        record.save()
        
        return render(request, 'upload.html', { 'message': f'File uploaded successfully. Prediction: {predicted_class}' })
    return redirect(upload)

def view_predictions(request):
    if request.session.get('admin'):
        # Admin view: show all predictions
        predictions = uploadtable.objects.select_related('uid').order_by('-id')
        is_admin = True
    elif request.session.get('uid'):
        # User view: show only their predictions
        uid = request.session['uid']
        try:
            user = regtable.objects.get(id=uid)
        except regtable.DoesNotExist:
            return redirect(login)
        predictions = uploadtable.objects.filter(uid=user).order_by('-id')
        is_admin = False
    else:
        return redirect(login)
    return render(request, 'view_predictions.html', {'predictions': predictions, 'is_admin': is_admin})