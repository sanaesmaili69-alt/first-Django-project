from django.shortcuts import render 
#from rest_framework.response import Response
#from rest_framework.decorators import api_view
# Create your views here.

def blog_home(request):
    return render(request, 'blog/blog-home.html')
def blog_single(request):
    return render(request, 'blog/blog-single.html')
#@api_view(['GET','POST','PUT'])
#def post_list(request):
#    return Response ({"message: ok"})