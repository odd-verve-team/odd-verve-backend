from rest_framework import generics, viewsets
from apps.artworks.models import Artwork
from apps.users.models import Profile, RoleTextChoices
from apps.users.permissions import IsArtist
from apps.users.serializers import (
    ArtistProfileDetailSerializer,
    ArtistDetailSerializer,
    ArtistArtworksListSerializer,
    ArtistArtworksCreateUpdateSerializer,
    ArtistProfileUpdateSerializer,
)


class ArtistDetailView(generics.RetrieveAPIView):
    queryset = Profile.objects.select_related("user")
    serializer_class = ArtistDetailSerializer


class ArtistProfileDetailUpdateView(generics.RetrieveUpdateAPIView):
    permission_classes = [IsArtist]

    def get_serializer_class(self):
        if self.request.method in ("PUT", "PATCH"):
            return ArtistProfileUpdateSerializer
        return ArtistProfileDetailSerializer

    def get_object(self):
        return Profile.objects.get(
            user=self.request.user
        )


class ArtistArtworksViewSet(viewsets.ModelViewSet):
    queryset = Artwork.objects.select_related("profile").all()
    permission_classes = [IsArtist]

    def get_serializer_class(self):
        if self.request.method == "GET":
            return ArtistArtworksListSerializer
        elif self.request.method in ("POST", "PUT", "PATCH"):
            return ArtistArtworksCreateUpdateSerializer
        return ArtistArtworksListSerializer

    def get_queryset(self):
        return self.queryset.filter(
            profile=self.request.user.profile
        )
