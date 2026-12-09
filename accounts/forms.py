from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.db.models import Q


# create account form 
class CreateAccountForm (UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User 
        fields = ['email' , "username" , "password1" , "password2"]



# edit user info form 
class EditUserForm (forms.ModelForm):
    class Meta:
        model = User
        fields = ['email' , 'username' , 'first_name' , 'last_name']

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")
        username = cleaned_data.get("username")
        if email and username:
            query = User.objects.filter(Q(email=email) | Q(username=username)).exclude(pk=self.instance.pk).exists()
            if query:
                raise forms.ValidationError("Username or Email Already exists")
        return cleaned_data