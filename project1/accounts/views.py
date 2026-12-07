from django.contrib.auth import get_user_model
from django.contrib import messages
from django.shortcuts import redirect, render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .forms import SignupForm
from django.contrib.auth import logout



User = get_user_model()


def login_view(request):

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, username=email, password=password)
        if user is None:
            messages.error(request, "Invalid email or password.")
            print("Authentication failed for email:", email)
            return render(request, 'accounts/login.html', {'email': email})
        

        login(request, user)
        messages.success(request, "Welcome to YAK - hotel!")
        return redirect('home')  # Redirect to the home page after successful login




    
    return render(request, 'accounts/login.html')



def signup_view(request):
    if request.method == 'POST':
        signup_form = SignupForm(request.POST)
        if signup_form.is_valid():
            email = signup_form.cleaned_data['email']
            password = signup_form.cleaned_data['password']

            # If your User model uses email as USERNAME_FIELD and has no username field, remove username=email
            user = User.objects.create_user(
                username=email, 
                email=email,
                password=password,
            )

            messages.success(request, "Account created successfully!")
            return redirect('login')

        print("Form is not valid")
        print(signup_form.errors)
        return render(request, 'accounts/signup.html', {'form': signup_form})

    print("Rendering signup view")
    return render(request, 'accounts/signup.html', {'form': SignupForm()})


def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('login')


