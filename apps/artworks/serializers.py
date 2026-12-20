from django.contrib.auth import get_user_model
from rest_framework import serializers
from apps.artworks.models import Artwork
from apps.users.models import User


class ArtistSerializer(serializers.ModelSerializer):
    first_name = serializers.CharField(
        source="profile.first_name", read_only=True, allow_null=True
    )
    last_name = serializers.CharField(
        source="profile.last_name", read_only=True, allow_null=True
    )
    avatar_url = serializers.ImageField(
        source="profile.avatar_url", read_only=True
    )

    class Meta:
        model = get_user_model()
        fields = ("id", "first_name", "last_name", "avatar_url")


class ArtworkListSerializer(serializers.ModelSerializer):
    artist = ArtistSerializer(source="profile.user", read_only=True)

    class Meta:
        model = Artwork
        fields = "__all__"
        read_only_fields = ("image_width", "image_height")


class ArtistDetailSerializer(ArtistSerializer):
    art_categories = serializers.SerializerMethodField()
    bio = serializers.CharField(source="profile.bio", read_only=True, allow_null=True)

    class Meta:
        model = get_user_model()
        fields = ArtistSerializer.Meta.fields + ("art_categories", "bio")

    def get_art_categories(self, user: User):
        profile = getattr(user, "profile", None)
        if profile is None:
            return []
        return list(
            profile.artworks.values_list("category", flat=True).distinct()
        )


class ArtworkDetailSerializer(serializers.ModelSerializer):
    artist = ArtistDetailSerializer(source="profile.user", read_only=True)

    class Meta:
        model = Artwork
        fields = (
            "id",
            "artist",
            "title",
            "description",
            "category",
            "painting_height",
            "painting_width",
            "price",
            "status",
            "is_featured",
            "year",
            "medium",
            "image_url",
            "image_width",
            "image_height",
            "created_at",
        )
        read_only_fields = ("image_width", "image_height")


class ArtworkSearchSerializer(serializers.ModelSerializer):
    artist = ArtistSerializer(read_only=True, source="profile.user")

    class Meta:
        model = Artwork
        fields = ("id", "title", "artist")


class ArtworkCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artwork
        fields = (
            "title",
            "description",
            "category",
            "painting_height",
            "painting_width",
            "price",
            "year",
            "medium",
            "image_url",
        )

    def create(self, validated_data: dict):
        user = self.context["request"].user
        return Artwork.objects.create(artist=user, **validated_data)
