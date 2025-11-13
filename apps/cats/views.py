from rest_framework import viewsets, status
from rest_framework.response import Response

from .models import SpyCat
from .serializers import SpyCatSerializer

class SpyCatViewSet(viewsets.ModelViewSet):
    queryset = SpyCat.objects.all()
    serializer_class = SpyCatSerializer

    def destroy(self, request, *args, **kwargs):
        cat = self.get_object()
        if hasattr(cat, 'mission') and cat.mission is not None:
            return Response(
                {"detail": "Cannot delete a cat that is assigned to a mission."},
                status=status.HTTP_400_BAD_REQUEST
            )
        return super().destroy(request, *args, **kwargs)
