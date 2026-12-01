from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()

class SignUpForm(UserCreationForm):
    """
    Django's built-in sign-up form (username + password twice, with all of 
    Django's password checks), plus a required email adress. 
    Saves a normal Django user.
    """

    email = forms.EmailField(
        required=True,
        help_text="We'll only use it if you forget your password.",
    )

    class Meta:
        model = User
        fields = ["username", "email"]

    def clean_email(self):
        """One account per email adress, ignoring upper/lower case."""
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email