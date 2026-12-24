from rest_framework import serializers

from socialglot_app.models import (Location, Meetup, Participant, Post,
                                   SocialUser)


class SocialUserSerializer(serializers.ModelSerializer):

    class Meta:
        model = SocialUser
        fields = ('id', 'username', 'email', 'age', 'bio', 'password', 'website',
                  'avatar', 'created_on', 'follower')

    def create(self, validated_data):
        user = super().create(validated_data)
        user.set_password(validated_data['password'])
        user.save()
        return user

    def update(self, instance, validated_data):
        user = super().update(instance, validated_data)
        try:
            user.set_password(validated_data['password'])
            user.save()
        except KeyError:
            pass
        return user


class PostSerializer(serializers.ModelSerializer):
    model = Post
    fields = ('image', 'post_user')


class LocationSerializer(serializers.ModelSerializer):
    model = Location
    fields = ('name', 'address')


class ParticipantSerializer(serializers.ModelSerializer):
    model = Participant
    fields = ('email')


class MeetupSerializer(serializers.ModelSerializer):
    model = Meetup
    fields = ('title', 'organizer_email', 'date', 'slug',
              'description', 'image', 'location', 'participants')
