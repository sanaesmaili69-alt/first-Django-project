from django.shortcuts import render
from website.models import posts
from website.forms import NameForm,PostModelForm
# Create your views here.
def test (request):
    if request.method == "POST":
        form=NameForm()
    return render(request , 'website/test.html',{'form':form})
def elements (request):
    return render(request , 'website/elements.html')
def about (request):
    return render(request , 'website/about.html')
def index (request):
    return render(request , 'website/index.html')
def contact (request):
    if request.method == "POST":
        form =PostModelForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form =PostModelForm()   
    return render(request , 'website/contact.html',{'form':form})     
        