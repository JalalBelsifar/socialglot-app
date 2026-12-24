from django.urls import path

from . import views

urlpatterns = [
#   path('', views.index, name='all-meetups'), # our-domain.com/meetups
  # path('<int:meetup_slug>/success', views.confirm_registration, name='confirm-registration'),
  # path('<int:meetup_slug>', views.meetup_details, name='meetup-detail'), # our-domain.com/meetups/<dynamic-path-segment>
  path("profile/<str:username>/", views.profile_view, name="profile"),
  # path('pro/<int:profile_id>/', views.profile, name='profile'),
  # path('follow/<int:follow_id>/', views.follow, name="follow"),
  # path('unfollow/<int:unfollow_id>/', views.unfollow, name="unfollow"),
  # path('edit_profile/<int:profile_id>/', views.edit_profile, name='edit_profile'),

]
