"""config URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from socialglot_app.views import indexView, welcomeUser
from account.views import login_view, signup_view, logout_view
from django.conf.urls.static import static
from django.conf import settings
from socialglot_app.views import edit_profile, profile, follow, unfollow, confirm_registration, meetup_details, SocialUserView
from rest_framework import routers
router = routers.DefaultRouter()
router.register(r'socialusers', SocialUserView, 'socialuser')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', indexView, name='homepage'),
    path('welcome/', welcomeUser),
    path('login/', login_view, name='login'),
    path('signup/', signup_view, name="signup"),
    path('logout/', logout_view, name='logout'),
    path('edit_profile/<int:profile_id>/', edit_profile, name='edit_profile'),
    path('api/', include(router.urls)),
    path('pro/<int:profile_id>/', profile, name='profile'),
    path('follow/<int:follow_id>/', follow, name="follow"),
    path('unfollow/<int:unfollow_id>/', unfollow, name="unfollow"),
    path('socialglot_app/', include('socialglot_app.urls')),
    path('<int:meetup_slug>/success', confirm_registration, name='confirm-registration'),
    path('meeting/<int:meetup_slug>/', meetup_details, name='meetup-detail'), # our-domain.com/meetups/<dynamic-path-segment>

   

]
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


