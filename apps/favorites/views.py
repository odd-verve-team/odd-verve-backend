from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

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
    serializer_class = FavoriteDeleteSerializer
    permission_classes = [IsAuthenticated]

    def destroy(self, request, *args, **kwargs):
        artwork_id = self.kwargs.get("pk")
        profile = getattr(request.user, "profile", None)
        favorite = Favorite.objects.filter(
            profile=profile,
            artwork_id=artwork_id,
        ).first()

        if favorite is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        favorite.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
