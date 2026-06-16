from django import forms 
from website.models import posts

class NameForm(forms.Form):
    name = forms.CharField(max_length=200)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)
    subject = forms.CharField(max_length=100)
    status = forms.BooleanField(required=False)
    discription = forms.CharField(widget=forms.Textarea)
    #image = forms.ImageField(upload_to='posts/images/', blank=True , null=True)
    
class PostModelForm(forms.ModelForm):
    class Meta:
        model = posts
        fields = '__all__'