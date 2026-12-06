from django.urls import path

from apps.users.views.artist_views import (
    ArtistDetailView,
    ArtistArtworksListView,
    ArtistArtworksCreateUpdateView,
    ArtistArtworksDeleteView,
    ArtistProfileDetailUpdateView
)

urlpatterns = [
    path("<int:pk>/", ArtistDetailView.as_view(), name="artist_detail"),
    path(
        "<int:pk>/profiles/",
        ArtistProfileDetailUpdateView.as_view(),
        name="artist_detail_profile",
    ),
    path("<int:pk>/profile/", ArtistProfileDetailUpdateView.as_view(), name="artist_update_profile"),
    path("artworks/", ArtistArtworksListView.as_view(), name="artist_artworks_list"),
    path("artworks/add/", ArtistArtworksCreateUpdateView.as_view(), name="artist_artwork_create"),
    path(
        "artworks/<int:pk>/",
        ArtistArtworksCreateUpdateView.as_view(),
        name="artist_artwork_update",
    ),
    path("artworks/<int:pk>/", ArtistArtworksDeleteView.as_view(), name="artist_artworks_delete")
]

app_name = "users"
