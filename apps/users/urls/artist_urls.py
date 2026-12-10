from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.users.views.artist_views import (
    ArtistArtworksViewSet,
    ArtistDetailView,
    ArtistProfileDetailUpdateView,
)

router = DefaultRouter()
router.register(r"artworks", ArtistArtworksViewSet, basename="artwork")


urlpatterns = [
    path("<int:pk>/", ArtistDetailView.as_view(), name="artist_detail"),
    path(
        "profile/",
        ArtistProfileDetailUpdateView.as_view(),
        name="artist_detail_profile",
    ),
    path("", include(router.urls)),
]

app_name = "users"
