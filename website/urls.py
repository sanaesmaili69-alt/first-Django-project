from django.urls import path
from .views import elements,contact,index,about,test

app_name = 'website'

urlpatterns =[
    path('about/', about, name='about'),
    path('index/', index, name='index'),
    path('contact/',contact, name='contact'),
    path('elements/',elements, name='elements'),
    path('test/', test, name='test'),
    #path('test2/', test2, name='test2')
]