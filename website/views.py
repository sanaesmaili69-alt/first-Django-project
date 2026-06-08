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
    form =PostModelForm()   
    return render(request , 'website/contact.html',{'form':form})     
        #print('poste')
    #elif request.method == "GET":
        #print('gete')    
    #return render(request, 'website/test.html')
    ##############################################
        #name = request.POST.get('name')
        #email = request.POST.get('email')
        #subject = request.POST.get('subject')
        #dicription = request.POST.get('discription')
        #message = request.POST.get('message')
        #status = request.POST.get('status')
       # print(name,email,subject,dicription,message,status)
        #obj= posts()
        #obj.name = name
        #obj.email = email
        #obj.discription = discription
        #obj.subject = subject
#def test2 (request):
    #return render(request , 'website/test.html')
    