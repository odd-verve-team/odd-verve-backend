from django.shortcuts import get_object_or_404
from rest_framework import generics

from apps.artworks.models import Artwork
from apps.users.models import Profile
from apps.users.serializers import (
    ArtistProfileDetailSerializer,
    ArtistDetailSerializer,
    ArtistProfileUpdateSerializer,
    ArtistArtworksListSerializer,
    ArtistArtworksCreateSerializer,
    ArtistArtworksUpdateSerializer,
)


class ArtistDetailView(generics.RetrieveAPIView):
    queryset = Profile.objects.select_related("user").all()
    serializer_class = ArtistDetailSerializer


class ArtistProfileDetailView(generics.RetrieveAPIView):
    queryset = Profile.objects.select_related("user").all()
    serializer_class = ArtistProfileDetailSerializer

    def get_object(self):
        return get_object_or_404(self.get_queryset(), user=self.request.user)


class ArtistProfileUpdateView(generics.UpdateAPIView):
    queryset = Profile.objects.select_related("user").all()
    serializer_class = ArtistProfileUpdateSerializer


class ArtistArtworksListView(generics.ListAPIView):
    serializer_class = ArtistArtworksListSerializer

    def get_queryset(self):
        return Artwork.objects.filter(user=self.request.user)


class ArtistArtworksCreateUpdateView(generics.CreateAPIView, generics.UpdateAPIView):
    serializer_class = ArtistArtworksCreateSerializer
    queryset = Artwork.objects.select_related("profile").all()


class ArtistArtworksDeleteView(generics.DestroyAPIView):
    def get_queryset(self):
        return self.queryset.filter(profile=self.request.user.profile).select_related(
            "profile"
        )
