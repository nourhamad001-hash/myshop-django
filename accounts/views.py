from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as l
from django.contrib.auth import views as v

def signup(request):
    if request.method == "POST":                   # UPPERCASE "POST"
        form = UserCreationForm(request.POST)
        
        User = form.save()
        l(request, User)              # logs the user in
        return redirect('pro')                 # make sure a url named 'pro' exists
    else:  # GET
        form = UserCreationForm()

    return render(request, 'pages/signup.html', {'form': form})
    
