from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import HttpResponseRedirect, render, reverse
# Create your views here.
from socialglot_app.models import SocialUser

from account.forms import LoginForm, SignupForm


# Create your views here.
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            user = authenticate(
                request,
                username=data['username'],
                password=data['password']
            )
            if user:
                login(request, user)
                return HttpResponseRedirect(
                    request.GET.get('next', reverse('homepage'))
                )
    form = LoginForm()
    return render(request, 'generic_form.html', {'form': form})


def signup_view(request):
    html = "generic_form.html"
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            new_user = SocialUser.objects.create_user(
                username=data.get("username"),
                password=data.get("password"),
                # firstname=data.get("firstname"),
                # lastname=data.get("lastname"),
                email=data.get("email"),
                bio=data.get("bio"),
                website=data.get("website"),
                age=data.get("age"),
            )
            login(request, new_user)
            return HttpResponseRedirect(reverse("homepage"))

    form = SignupForm()
    context = {"form": form}
    return render(request, html, context)


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse('login'))