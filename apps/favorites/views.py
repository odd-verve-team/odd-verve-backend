from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from apps.favorites.models import Favorite
from apps.favorites.serializers import (
    FavoriteListSerializer,
    FavoriteDeleteSerializer, FavoriteCreateSerializer,
)


class FavoriteListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method == "GET":
            return FavoriteListSerializer
        return FavoriteCreateSerializer

    def get_queryset(self):
        queryset = Favorite.objects.select_related("artwork", "profile").order_by("id")
        return queryset.filter(profile=self.request.user.profile.id)


class FavoriteDeleteView(generics.DestroyAPIView):
    queryset = Favorite.objects.select_related("artwork", "profile").all()
    serializer_class = FavoriteDeleteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Favorite.objects.select_related("artwork", "profile")
        return queryset.filter(profile=self.request.user.profile.id)
