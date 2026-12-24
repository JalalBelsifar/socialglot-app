from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import  SocialUser
from .models import Meetup, Location, Participant


class CustomGlotAdmin(UserAdmin):
  model = SocialUser
  fieldsets = (
    *UserAdmin.fieldsets, (
      'custom', 
      {
        'fields': (
          'age', 'website', 'bio', 'avatar', 'follower',
        )
      }
    )
  )


admin.site.register(SocialUser, CustomGlotAdmin)
admin.site.register(Meetup)
admin.site.register(Location)
admin.site.register(Participant)

