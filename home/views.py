from django.shortcuts import render
from django.http import HttpResponse
from .models import Contact

def home(request):
    records = Contact.objects.all()
    context = {
        'records': records
    }
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone =  request.POST.get('phone')

        contact = Contact(name=name, email=email, phone=phone)

        if contact:
            contact.save()
            print("The data has been saved to the database")
        else:
            print("Data is not saved")

    
    return  render(request ,'index.html',context) 