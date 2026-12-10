from typing import Any, Optional

from django.contrib.auth import get_user_model, authenticate
from django.contrib.auth.models import update_last_login
from django.db import transaction
from django.utils.translation import gettext_lazy as _
from email_validator import validate_email, EmailNotValidError
from rest_framework import exceptions, serializers
from rest_framework.exceptions import ValidationError
from rest_framework_simplejwt.serializers import AuthUser
from rest_framework_simplejwt.settings import api_settings
from rest_framework_simplejwt.tokens import Token, RefreshToken

from apps.artworks.models import Artwork
from apps.users.models import Profile, Address, SocialMedia


class TokenObtainSerializer(serializers.Serializer):
    email = get_user_model().EMAIL_FIELD
    token_class: Optional[type[Token]] = None

    default_error_messages = {
        "no_active_account": _("No active account found with the given credentials")
    }

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

        self.fields[self.email] = serializers.EmailField(write_only=True)

    def validate(self, attrs: dict[str, Any]) -> dict[Any, Any]:
        authenticate_kwargs = {
            "email": attrs[self.email],
        }
        try:
            authenticate_kwargs["request"] = self.context["request"]
        except KeyError:
            pass

        self.user = authenticate(**authenticate_kwargs)

        if self.user is None:
            raise ValidationError(detail="User not found or email is invalid")

        if not api_settings.USER_AUTHENTICATION_RULE(self.user):
            raise exceptions.AuthenticationFailed(
                self.error_messages["no_active_account"],
                "no_active_account",
            )
        return {}

    @classmethod
    def get_token(cls, user: AuthUser) -> Token:
        return cls.token_class.for_user(user)


class CustomTokenObtainSerializer(TokenObtainSerializer):
    token_class = RefreshToken

    def validate(self, attrs: dict[str, Any]) -> dict[str, str]:
        data = super().validate(attrs)

        refresh = self.get_token(self.user)

        data["refresh_token"] = str(refresh)
        data["access_token"] = str(refresh.access_token)

        if api_settings.UPDATE_LAST_LOGIN:
            update_last_login(None, self.user)

        return data


class AuthenticationSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def create(self, validated_data):
        return get_user_model().objects.create_user(**validated_data)

    def validate_email(self, value):
        try:
            validate_email(value, check_deliverability=True)
        except EmailNotValidError as e:
            raise ValidationError(detail=f"Email is incorrect: {e}")
        return value


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ("country", "city", "postal_code")


class SocialMediaSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialMedia
        fields = ("instagram", "telegram", "twitter", "facebook")


class ArtworkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artwork
        fields = ("id", "image_url", "image_width", "image_height")


class ArtistDetailSerializer(serializers.ModelSerializer):
    address = AddressSerializer(read_only=True)
    social_media = SocialMediaSerializer(read_only=True)
    artworks = ArtworkSerializer(read_only=True, many=True)

    class Meta:
        model = Profile
        fields = (
            "first_name",
            "last_name",
            "bio",
            "address",
            "social_media",
            "style",
            "statement",
            "artworks",
            "avatar_url",
        )


class ArtistProfileDetailSerializer(serializers.ModelSerializer):
    email = serializers.SlugRelatedField(
        read_only=True, slug_field="email", source="user"
    )
    address = AddressSerializer(read_only=True)
    social_media = SocialMediaSerializer(read_only=True)

    class Meta:
        model = Profile
        fields = (
            "id",
            "email",
            "first_name",
            "last_name",
            "avatar_url",
            "phone_number",
            "bio",
            "statement",
            "style",
            "art_categories",
            "address",
            "social_media",
        )


class ArtistProfileUpdateSerializer(ArtistProfileDetailSerializer):
    email = serializers.EmailField(source="user.email", read_only=True)
    address = AddressSerializer(required=False, allow_null=True)
    social_media = SocialMediaSerializer(required=False, allow_null=True)

    @transaction.atomic
    def update(self, instance, validated_data):
        address_data = validated_data.pop("address", None)
        social_media_data = validated_data.pop("social_media", None)

        instance = super().update(instance, validated_data)

        if address_data is not None:
            Address.objects.update_or_create(
                profile=instance,
                defaults=address_data,
            )

        if social_media_data is not None:
            SocialMedia.objects.update_or_create(
                profile=instance,
                defaults=social_media_data,
            )

        return instance


class ArtistArtworksListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artwork
        fields = (
            "id",
            "title",
            "painting_length",
            "painting_width",
            "year",
            "medium",
            "status",
            "created_at",
            "image_url",
        )


class ArtistArtworksCreateUpdateSerializer(serializers.ModelSerializer):
    def create(self, validated_data):
        profile = self.context["request"].user.profile
        artwork = Artwork.objects.create(profile=profile, **validated_data)
        return artwork

    class Meta:
        model = Artwork
        fields = (
            "title",
            "painting_length",
            "painting_width",
            "year",
            "medium",
            "category",
            "description",
            "price",
            "image_url",
        )


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = get_user_model()
        fields = ("id", "email", "role", "application_status")


class UserProfileDetailSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source="user.email", read_only=True)
    address = AddressSerializer(read_only=True)

    class Meta:
        model = Profile
        fields = (
            "id",
            "first_name",
            "last_name",
            "email",
            "phone_number",
            "address",
            "avatar_url",
        )


class UserProfileUpdateSerializer(UserProfileDetailSerializer):
    address = AddressSerializer(required=False, allow_null=True)

    @transaction.atomic
    def update(self, instance, validated_data):
        address_data = validated_data.pop("address", None)
        instance = super().update(instance, validated_data)

        if address_data is not None:
            try:
                address_obj = instance.address
                for attr, value in address_data.items():
                    setattr(address_obj, attr, value)
                address_obj.save()
            except Address.DoesNotExist:
                Address.objects.create(profile=instance, **address_data)

        return instance
