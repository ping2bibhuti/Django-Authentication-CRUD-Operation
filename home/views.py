from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Profile
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url="login")
def index(request):

  # check anonymous user
  if request.user.is_anonymous:
    return redirect('/login')
  #return render(request, 'index.html')

  peoples =[
    {"name":"Santosh", "age": 20},
    {"name":"Rakesh", "age": 17},
    {"name":"Radhika", "age": 22},
    {"name":"Sitakanta", "age": 16},
    {"name":"Kailash", "age": 24},
  ]


  text = """
      Lorem ipsum dolor sit amet consectetur adipisicing elit. 
  """

  fruits = ['Banana','Orange','Grapes','Apple','Kiwi']

  # return HttpResponse('Hey I am Django server!')
  return render(request, 'index.html', context={'peoples':peoples,'text':text,'fruits':fruits})

@login_required(login_url="login")
def success(request):
  return render(request, 'success.html')

@login_required(login_url="login")
def about(request):
  return render(request, 'about.html')

def loginUser(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    password = request.POST.get('password')

    user = User.objects.filter(username = username)
    if not user.exists():
      messages.error(request, "Invalid Username!")
      # Check the user is authenticated or anonymous user
      if not request.user.is_authenticated:
        print(request.user)
        print('User is not logged in')
      return redirect('login')
    
    user = authenticate(username=username, password=password)
    if user is None:
          messages.error(request, "Invalid Password!")
          return redirect('login')
    else:
       login(request, user)
       # Check the user is authenticated
       if request.user.is_authenticated:
          print(request.user)
          print('User is logged in')
       return redirect('/') # show index/home page

  return render(request, 'login.html')

def logoutUser(request):
  logout(request)
  return redirect('/login')


def registerUser(request):
  if request.method == 'POST':
      first_name = request.POST.get('first_name')
      last_name = request.POST.get('last_name')
      username = request.POST.get('username')
      userpassword = request.POST.get('userpassword')
      profile_image = request.FILES.get('profile_image')

      user = User.objects.filter(username = username)

      if user.exists():
        messages.error(request, "Name allready exist! please try again.")
        return redirect('/register')

      user = User.objects.create(
        first_name = first_name,
        last_name = last_name,
        username = username,
        is_active=True,
        is_staff=True,
        is_superuser=True
      )

      user.set_password(userpassword)
      user.save()

      messages.success(request, "Account created successfully!")

      # Create Profile and save image
      Profile.objects.create(
          user=user,
          profile_image=profile_image
      )

      return redirect('/register')
    
  return render(request, 'register.html')

  
  
