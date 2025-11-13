from .models import Target, Mission
from rest_framework import serializers

class TargetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Target
        fields = '__all__'
        read_only_fields = ['mission']

    def update(self, instance, validated_data):
        if instance.completed or (instance.mission and instance.mission.completed):
            raise serializers.ValidationError("Cannot update a completed target or mission.")
        instance.notes = validated_data.get('notes', instance.notes)
        instance.completed = validated_data.get('completed', instance.completed)
        instance.save()

        if instance.mission.targets.filter(completed=False).count() == 0:
            instance.mission.completed = True
            instance.mission.save()
        return instance


class MissionSerializer(serializers.ModelSerializer):
    targets = TargetSerializer(many=True)

    class Meta:
        model = Mission
        fields = ['id', 'cat', 'completed', 'targets']

    def validate_targets(self, value):
        if not (1 <= len(value) <= 3):
            raise serializers.ValidationError("Mission must have 1 to 3 targets.")
        return value

    def create(self, validated_data):
        targets_data = validated_data.pop('targets')
        mission = Mission.objects.create(**validated_data)
        for target_data in targets_data:
            Target.objects.create(mission=mission, **target_data)
        return mission

    def update(self, instance, validated_data):
        targets_data = validated_data.pop('targets', None)
        if 'cat' in validated_data:
            instance.cat = validated_data['cat']
            if instance.cat and Mission.objects.filter(cat=instance.cat, completed=False).exclude(id=instance.id).exists():
                raise serializers.ValidationError("This cat already has an active mission.")
        instance.completed = validated_data.get('completed', instance.completed)
        instance.save()

        if targets_data:
            for target_data in targets_data:
                target_id = target_data.get('id')
                if target_id:
                    target = instance.targets.get(id=target_id)
                    if target.completed or instance.completed:
                        raise serializers.ValidationError("Cannot update notes on completed target or mission.")
                    target.notes = target_data.get('notes', target.notes)
                    target.completed = target_data.get('completed', target.completed)
                    target.save()
        return instance


class AssignCatSerializer(serializers.Serializer):
    cat_id = serializers.IntegerField()