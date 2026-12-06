from django.urls import path
from apps.users.views.user_views import (
    send_authentication_code_view,
    authenticate_user_view,
    UserProfileDetailView,
    UserProfileUpdateView, logout_user_view,
)

urlpatterns = [
    path("authenticate/", authenticate_user_view, name="authenticate"),
    path("code/", send_authentication_code_view, name="send_email_code"),
    path("profile/", UserProfileDetailView.as_view(), name="user_detail_profile"),
    path("profile/", UserProfileUpdateView.as_view(), name="user_profile_update"),
    path("logout/", logout_user_view, name="user_logout"),
]

app_name = "users"
