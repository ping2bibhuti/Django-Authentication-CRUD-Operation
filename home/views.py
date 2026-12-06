from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# Create your views here.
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

  cities = [
    {"name": "Mumbai", "population": "19,000,000", "country": "India"},
    {"name": "Calcutta", "population": "15,000,000", "country": "India"},
    {"name": "New York", "population": "20,000,000", "country": "USA"},
    {"name": "Chicago", "population": "7,000,000", "country": "USA"},
    {"name": "Tokyo", "population": "33,000,000", "country": "Japan"},
  ]

  text = """
      Lorem ipsum dolor sit amet consectetur adipisicing elit. Obcaecati blanditiis est cum velit placeat veritatis deserunt culpa provident laboriosam qui sint tenetur quibusdam nobis commodi eum totam reprehenderit asperiores dicta voluptate, voluptates suscipit officiis, dolores sequi quis. Provident eum velit eius consequatur aperiam nisi quis distinctio laborum necessitatibus. Placeat, animi? Voluptate excepturi, maxime dignissimos quam distinctio fugiat labore fuga, tempora molestias animi tenetur sequi omnis esse unde voluptatum nisi autem ut quidem, modi veniam optio facilis! Officia delectus explicabo eos itaque nobis quam a architecto exercitationem saepe amet ipsa corporis, repellendus doloribus consectetur blanditiis natus possimus sed quisquam et iusto?
  """

  fruits = ['Banana','Orange','Grapes','Apple','Kiwi']

  
  # return HttpResponse('Hey I am Django server!')
  return render(request, 'index.html', context={'peoples':peoples,'text':text,'fruits':fruits})

def success(request):
  return render(request, 'success.html')

def about(request):
  return render(request, 'about.html')

def loginUser(request):
  if request.method == 'POST':
    username = request.POST.get('username')
    password = request.POST.get('password')

    user = authenticate(username=username, password=password)

    if user is not None:
      # A backend authenticated the credentials
      login(request, user)
      return redirect('/')
    else:
      # No backend authenticated the credentials
      return render(request, 'login.html')
    
  return render(request, 'login.html')

def logoutUser(request):
  logout(request)
  return redirect('/login')
  
  
