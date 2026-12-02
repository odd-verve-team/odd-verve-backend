from django.urls import path

from apps.users.views.artist_views import (
    ArtistProfileDetailView,
    ArtistProfileUpdateView,
    ArtistDetailView,
    ArtistArtworksListView,
    ArtistArtworksCreateUpdateView,
    ArtistArtworksDeleteView,
)

urlpatterns = [
    path("<int:pk>/", ArtistDetailView.as_view(), name="artist_detail"),
    path(
        "profiles/<int:pk>/",
        ArtistProfileDetailView.as_view(),
        name="artist_detail_profile",
    ),
    path("profile/", ArtistProfileUpdateView.as_view(), name="artist_update_profile"),
    path("artworks/", ArtistArtworksListView.as_view(), name="artist_artworks_list"),
    path("artworks/", ArtistArtworksCreateUpdateView.as_view(), name="artist_artwork_create"),
    path(
        "artworks/<int:pk>/",
        ArtistArtworksCreateUpdateView.as_view(),
        name="artist_artwork_update",
    ),
    path("artworks/<int:pk>/", ArtistArtworksDeleteView.as_view(), name="artist_artworks_delete")
]

app_name = "users"
