Google authentication setup:
- first install the auth library
pip install django-allauth

add the the library to installed apps like this: 
'allauth',
'allauth.account',
'allauth.socialaccount',
'allauth.socialaccount.providers.google',