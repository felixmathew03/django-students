from django import forms 

class SigninForm(forms.Form):
    username = forms.CharField(
        label='Username',
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'Enter username'
        }),
        error_messages={
            'required':'Username is required'
        }
    )
    
    password = forms.CharField(
            label='Password',
            min_length=3,
            required=True,
            widget=forms.PasswordInput(attrs={
                'class':'form-control',
                'placeholder':'Enter password'
            }),
            error_messages={
                'required':'Username is required'
            }
        )