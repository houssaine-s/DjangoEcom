from django.shortcuts import redirect, render
from django.contrib import messages
from .forms import SignUpForm, AdminSignUpForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import make_password
from .forms import LoginForm
from .models import User, Livreur, Admin

#Sign up methode for user or livreur
def SignUp(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            if form.cleaned_data['is_livreur']:
                user = Livreur(
                    firstname=form.cleaned_data['firstname'],
                    lastname=form.cleaned_data['lastname'],
                    email=form.cleaned_data['email'],
                    telephone=form.cleaned_data['telephone'],
                    adresse=form.cleaned_data['adresse'],
                )
                #############################
                user.is_livreur = True
                #############################
            else:
                user = User(
                    firstname=form.cleaned_data['firstname'],
                    lastname=form.cleaned_data['lastname'],
                    email=form.cleaned_data['email'],
                )
            user.password = make_password(form.cleaned_data["password"])  
            user.save()            
            new_user = authenticate(
                request,
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"],
            )
            if new_user is not None:
                login(request, new_user)
                return redirect('index')
            else:
                print("User authentication failed")
        else:
            messages.error(request, "Error")
    else:
        form = SignUpForm()
    return render(request, 'register.html', {'form': form})


#Sign up methode for Admin

def AdminSignUp(request):
    if request.method == "POST":
        form = AdminSignUpForm(request.POST)
        if form.is_valid():
            user = Admin(
                firstname=form.cleaned_data['firstname'],
                lastname=form.cleaned_data['lastname'],
                email=form.cleaned_data['email'],
                telephone=form.cleaned_data['telephone'],
                adresse=form.cleaned_data['adresse'],
            )
            ###############################
            user.is_admin = True
            ###############################
            user.password = make_password(form.cleaned_data["password"])
            user.save()
            new_user = authenticate(
                request,
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"],
            )
            if new_user is not None:
                login(request, new_user)
                return redirect('index')
            else:
                print("User authentication failed")
        else:
            messages.error(request, "Error")
    else:
        form = AdminSignUpForm()
    return render(request, 'admin_register.html', {'form': form})



# def SignUp(request):
#     if request.method == "POST":
#         form = SignUpForm(request.POST)
#         if form.is_valid():
#             user = form.save(commit=False)
#             user.password = make_password(form.cleaned_data["password"])  
#             user.save()            
#             new_user = authenticate(
#                 request,
#                 email=form.cleaned_data["email"],
#                 password=form.cleaned_data["password"],
#                 )
#             if new_user is not None:
#                 login(request, new_user)
#                 return redirect('home')
#             else:
#                 print("User authentication failed")
#         else:
#             messages.error(request, "Error")
#     else:
#         form = SignUpForm()
#     return render(request, 'register.html', {'form': form})


# def Login(request):
#     if request.method == 'POST':
#         form = LoginForm(request.POST)
#         if form.is_valid():
#             email = form.cleaned_data['email']
#             password = form.cleaned_data['password']
#             usr = authenticate(request, email=email, password=password)
#             if usr is not None:
#                 login(request, usr)
#                 return redirect('home')
#             else:
#                 form.add_error(None, "Invalid email or password")
#     else:
#         form = LoginForm()
#     return render(request, 'login.html', {'form': form})


#Login methode for user or livreur

def Login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            is_livreur = form.cleaned_data['is_livreur']
            
            usr = authenticate(request, email=email, password=password)
            
            if usr is not None:
                if is_livreur:
                    try:
                        Livreur.objects.get(email=email)
                    except Livreur.DoesNotExist:
                        form.add_error(None, "This email is not registered as a Livreur")
                        return render(request, 'login.html', {'form': form})
                else:
                    # Check if the user is a Livreur but did not check the Livreur checkbox
                    if Livreur.objects.filter(email=email).exists():
                        form.add_error(None, "You must log in as a Livreur")
                        return render(request, 'login.html', {'form': form})

                login(request, usr)
                return redirect('index')
            else:
                form.add_error(None, "Invalid email or password")
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})



#Login methode for Admin
def AdminLogin(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            try:
                admin = Admin.objects.get(email=email)
            except Admin.DoesNotExist:
                form.add_error(None, "This email is not registered as an Admin")
                return render(request, 'admin_login.html', {'form': form})
            
            usr = authenticate(request, email=email, password=password)
            
            if usr is not None:
                login(request, usr)
                return redirect('index')
            else:
                form.add_error(None, "Invalid email or password")
    else:
        form = LoginForm()
    return render(request, 'admin_login.html', {'form': form})



#Logout methode
def Logout(request):
    logout(request)
    messages.success(request, "you have succefully logged out.")
    return redirect('index')