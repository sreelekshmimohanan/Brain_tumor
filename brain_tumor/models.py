from django.db import models



class regtable(models.Model):
    name=models.CharField(max_length=150)
    phone_number=models.CharField(max_length=120)
    email=models.CharField(max_length=120)
    password=models.CharField(max_length=120) 



class Patient(models.Model):
    uid = models.ForeignKey(regtable, on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    age = models.IntegerField()
    dob = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)


class uploadtable(models.Model):
    uid=models.ForeignKey(regtable,on_delete=models.CASCADE)
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE, null=True, blank=True)
    uploadfile=models.FileField(upload_to='uploads/')
    result=models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)



    