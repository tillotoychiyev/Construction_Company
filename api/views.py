from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly

from .serializers import ConstructionCompanySerializer, BuildingSerializer, CommentSerializer
from .models import Comment, ConstructionCompany, Building

class ConstructionCompanyViewSet(ModelViewSet):
    queryset = ConstructionCompany.objects.all()
    serializer_class = ConstructionCompanySerializer
    permission_classes = [IsAuthenticated]

class BuildingViewSet(ModelViewSet):
    queryset = Building.objects.all()
    serializer_class = BuildingSerializer
    permission_classes = [IsAuthenticated]

class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]