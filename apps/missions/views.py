from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Mission, Target
from .serializers import MissionSerializer, TargetSerializer, AssignCatSerializer
from cats.models import SpyCat


class MissionViewSet(viewsets.ModelViewSet):
    queryset = Mission.objects.all()
    serializer_class = MissionSerializer

    def destroy(self, request, *args, **kwargs):
        mission = self.get_object()
        if mission.cat is not None:
            return Response({"detail": "Cannot delete a mission assigned to a cat."},
                            status=status.HTTP_400_BAD_REQUEST)
        return super().destroy(request, *args, **kwargs)


    @action(detail=True, methods=['patch'], url_path='targets/(?P<target_id>[^/.]+)')
    def update_target(self, request, pk=None, target_id=None):
        mission = self.get_object()
        target = mission.targets.get(pk=target_id)
        serializer = TargetSerializer(target, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        if target.completed or mission.completed:
            return Response({"detail": "Cannot update notes on completed target/mission."},
                            status=status.HTTP_400_BAD_REQUEST)
        serializer.save()
        return Response(serializer.data)

    @action(detail=True, methods=['post'], url_path='assign-cat', serializer_class=AssignCatSerializer)
    def assign_cat(self, request, pk=None):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        mission = self.get_object()
        cat_id = serializer.validated_data['cat_id']
        cat = SpyCat.objects.get(pk=cat_id)

        if Mission.objects.filter(cat=cat, completed=False).exists():
            return Response({"detail": "This cat already has an active mission."},
                            status=status.HTTP_400_BAD_REQUEST)

        mission.cat = cat
        mission.save()
        return Response(self.get_serializer(mission).data)
