from django.shortcuts import redirect, render
from rest_framework import viewsets

from socialglot_app.models import SocialUser

from .forms import EditProfileForm, RegistrationForm
from .models import Meetup, Participant, Post
from .serializers import (LocationSerializer, MeetupSerializer,
                          ParticipantSerializer, PostSerializer,
                          SocialUserSerializer)

# Create your views here.


def indexView(request):
    meetups = Meetup.objects.all()
    meetups_u = SocialUser.objects.all()

    context = {
        'meetups': meetups,
        'meetups2' : meetups_u,
    }
    return render(request, 'home.html', context)

def profile(request, profile_id):
    profile_user = SocialUser.objects.get(id=profile_id)
    follow_user = profile_user.follower.all().count()
    profile_post = Post.objects.filter(post_user=request.user)

    # breakpoint()
    return render(request, 'pro.html', {'profile_user': profile_user, 'follow_user': follow_user, 'profile_post':profile_post})

def edit_profile(request, profile_id):
    '''ability to edit users profile'''
    profile_user = SocialUser.objects.get(id=profile_id)
    if request.method == 'POST':
        form = EditProfileForm(request.POST, request.FILES)
        if form.is_valid():
            data = form.cleaned_data
            profile_user.username=data['username']
            profile_user.bio=data['bio']
            profile_user.email=data['email']
            profile_user.avatar=data['avatar']
            profile_user.save()
            return redirect('/')
    else:
        form = EditProfileForm(initial={
            'username': profile_user.username,
            'bio': profile_user.bio,
            'email': profile_user.email,
            'avatar': profile_user.avatar,
        })
    context = {'form': form}
    return render(request, 'edit_profile.html', context)

def follow(request, follow_id):
    follow = SocialUser.objects.get(id=follow_id)
    request.user.follower.add(follow.id)
    return redirect('/')

def unfollow(request, unfollow_id):
    unfollow = SocialUser.objects.get(id=unfollow_id)
    request.user.follower.remove(unfollow.id)
    return redirect('/')



def profile_view(request, username):
    social_holder = {}
    user_insta = SocialUser.objects.filter(username=username).first()
    profile_insta = SocialUser.objects.get(username=username)
    user_following = request.user.follower.all()
    # notifications = Notification.objects.filter(notify=profile_insta)
    social_holder["user_following"] = user_following
    social_holder["pro"] = profile_insta
    # social_holder["notifications"] = notifications


    return render(request, "profile.html", social_holder)


def meetup_details(request, meetup_slug):
    try:
        selected_meetup = Meetup.objects.get(id=meetup_slug)
        if request.method == 'GET':
            registration_form = RegistrationForm()
        else:
            registration_form = RegistrationForm(request.POST)
            if registration_form.is_valid():
                user_email = registration_form.cleaned_data['email']
                participant, _ = Participant.objects.get_or_create(email=user_email)
                selected_meetup.participants.add(participant)
                return redirect('confirm-registration', meetup_slug=meetup_slug)

        return render(request, 'meetup-details.html', {
                'meetup_found': True,
                'meetup': selected_meetup,
                'form': registration_form
            })
    except Exception as exc:
        return render(request, 'meetup-details.html', {
            'meetup_found': False
        })


def welcomeUser(request):
    user = request.user
    context = {'user': user}
    return render(request, 'welcome.html', context)

def confirm_registration(request, meetup_slug):
    meetup = Meetup.objects.get(id=meetup_slug)
    return render(request, 'registration-success.html', {
        'organizer_email': meetup.organizer_email
    })


class SocialUserView(viewsets.ModelViewSet):
    serializer_class = SocialUserSerializer
    queryset = SocialUser.objects.all()
