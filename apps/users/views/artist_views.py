from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from apps.artworks.models import Artwork
from apps.users.models import Profile, User, RoleTextChoices
from apps.users.serializers import (
    ArtistProfileDetailSerializer,
    ArtistDetailSerializer,
    ArtistArtworksListSerializer,
    ArtistArtworksCreateSerializer, ArtistProfileUpdateSerializer,
)


class ArtistDetailView(generics.RetrieveAPIView):
    queryset = Profile.objects.select_related("user").all()
    serializer_class = ArtistDetailSerializer
    permission_classes = [IsAuthenticated]


class ArtistProfileDetailUpdateView(generics.RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method in ("PUT", "PATCH"):
            return ArtistProfileUpdateSerializer
        return ArtistProfileDetailSerializer

    def get_object(self):
        return Profile.objects.get(user__id=self.kwargs.get("pk"), user__role=RoleTextChoices.ARTIST)


class ArtistArtworksListView(generics.ListAPIView):
    serializer_class = ArtistArtworksListSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Artwork.objects.filter(profile=self.request.user.profile)


class ArtistArtworksCreateUpdateView(generics.CreateAPIView, generics.UpdateAPIView):
    serializer_class = ArtistArtworksCreateSerializer
    queryset = Artwork.objects.select_related("profile").all()
    permission_classes = [IsAuthenticated]


class ArtistArtworksDeleteView(generics.DestroyAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return self.queryset.filter(profile=self.request.user.profile).select_related(
            "profile"
        )
