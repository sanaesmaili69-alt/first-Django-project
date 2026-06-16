from django.urls import path
from .views import *

app_name = 'blog'

urlpatterns =[
    path('blog-single', blog_single, name='blog-single'),
    path('blog-home/', blog_home, name='blog-home'),
    #path('post_list/' ,post_list, name='post_list')
]