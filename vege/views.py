from django.shortcuts import render, redirect
from .models import *

from django.conf import settings
from django.contrib.auth.decorators import login_required


# Create your views here.

@login_required(login_url="login")
def receipes(request):
  if request.method == "POST":
    data = request.POST
    receipe_name = data.get('receipe_name')
    receipe_desc = data.get('receipe_desc')
    receipe_image = request.FILES.get('receipe_image')

    print(receipe_name)
    print(receipe_desc)
    print(receipe_image)

    Receipe.objects.create(
      receipe_name = receipe_name,
      receipe_desc = receipe_desc,
      receipe_image = receipe_image
    )
    return redirect('/receipes/')

  # Get the receipe data
  queryset = Receipe.objects.all()

  if request.GET.get('search'):
    queryset = queryset.filter(receipe_name__icontains = request.GET.get('search'))

  context = {'receipes': queryset}
  return render(request, "receipes.html", context)



def update_receipe(request, id):
  queryset = Receipe.objects.get(id = id)
  context = {'receipe':queryset}

  if request.method == "POST":
    data = request.POST

    receipe_name = data.get('receipe_name')
    receipe_desc = data.get('receipe_desc')
    receipe_image = request.FILES.get('receipe_image')

    queryset.receipe_name = receipe_name
    queryset.receipe_desc = receipe_desc

    if receipe_image:
      queryset.receipe_image = receipe_image

    queryset.save()
    return redirect('/receipes/')

  return render(request, 'update_receipe.html', context)



def delete_receipe(request, id):
  queryset = Receipe.objects.get(id = id)
  queryset.delete()
  return redirect('/receipes/')


