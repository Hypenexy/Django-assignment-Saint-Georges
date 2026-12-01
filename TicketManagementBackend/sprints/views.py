from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
    get_object_or_404,
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Sprint
from .paginators import SprintPagination
from .permissions import IsAdminOrReadOnly, IsAdminRole
from .serializers import SprintSerializer


class SprintListCreateView(ListCreateAPIView):
    queryset = Sprint.objects.all().order_by("id")
    serializer_class = SprintSerializer
    pagination_class = SprintPagination
    permission_classes = [IsAdminOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class SprintDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Sprint.objects.all()
    serializer_class = SprintSerializer
    permission_classes = [IsAdminOrReadOnly]


class CloseSprintView(APIView):
    permission_classes = [IsAdminRole]

    def post(self, request, pk):
        sprint = get_object_or_404(Sprint, pk=pk)
        sprint.status = Sprint.CLOSED
        sprint.save(update_fields=["status", "updated_at"])
        return Response(SprintSerializer(sprint).data)
