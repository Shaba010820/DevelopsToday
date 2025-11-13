import requests
from rest_framework import serializers
from .models import SpyCat
from missions.models import Mission


class SpyCatSerializer(serializers.ModelSerializer):
    class Meta:
        model = SpyCat
        fields = '__all__'


    def validate_breed(self, value):
        response = requests.get("https://api.thecatapi.com/v1/breeds")
        if response.status_code != 200:
            raise serializers.ValidationError("Cannot validate breed at this time.")
        breeds = [b["name"] for b in response.json()]
        if value not in breeds:
            raise serializers.ValidationError("Invalid cat breed")
        return value

    def validate(self, attrs):

        if self.instance:
            forbidden_fields = []
            if 'name' in attrs and attrs['name'] != self.instance.name:
                forbidden_fields.append('name')
            if 'breed' in attrs and attrs['breed'] != self.instance.breed:
                forbidden_fields.append('breed')
            if 'years_of_experience' in attrs and attrs['years_of_experience'] != self.instance.breed:
                forbidden_fields.append('years_of_experience')

            if forbidden_fields:
                raise serializers.ValidationError(
                    {field: "This field cannot be updated." for field in forbidden_fields}
                )

        cat = attrs.get('id') or self.instance.id if self.instance else None
        if cat and Mission.objects.filter(cat=cat, completed=False).exists():
            raise serializers.ValidationError("This cat already has an active mission.")
        return attrs
