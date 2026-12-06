from django.urls import path
from apps.users.views.user_views import (
    send_authentication_code_view,
    authenticate_user_view,
    logout_user_view, UserProfileDetailUpdateView,
)

urlpatterns = [
    path("authenticate/", authenticate_user_view, name="authenticate"),
    path("code/", send_authentication_code_view, name="send_email_code"),
    path("profile/", UserProfileDetailUpdateView.as_view(), name="user_detail_or_update_profile"),
    path("logout/", logout_user_view, name="user_logout"),
]

app_name = "users"
