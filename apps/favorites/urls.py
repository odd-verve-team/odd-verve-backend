from django.urls import path

from apps.favorites.views import (
    FavoriteListCreateView,
    FavoriteDeleteView,
)

urlpatterns = [
    path("", FavoriteListCreateView.as_view(), name="favorites"),
    path("<int:pk>/", FavoriteDeleteView.as_view(), name="delete_favorite"),
]
