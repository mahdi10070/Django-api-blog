from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenRefreshView, TokenVerifyView

urlpatterns = [
    # register
    path("register/", views.RegistrationApiView.as_view(), name="register"),
    # token login
    path(
        "token-login/",
        views.CustomObtainAuthToken.as_view(),
        name="token-login",
    ),
    path(
        "token-logout/",
        views.CustomDiscardAuthToken.as_view(),
        name="token-logout",
    ),
    # jwt token login
    path(
        "jwt/create/token/",
        views.CustomTokenObtainPairView.as_view(),
        name="jwt-create-token",
    ),
    path(
        "jwt/refresh/token/",
        TokenRefreshView.as_view(),
        name="jwt-refresh-token",
    ),
    path(
        "jwt/verify/token", TokenVerifyView.as_view(), name="jwt-verify-token"
    ),
    # change password
    path(
        "change-password/",
        views.ChangePasswordApiView.as_view(),
        name="change-password",
    ),
    # profile
    path("profile/", views.ProfileApiView.as_view(), name="profile"),
    # activation email
    path(
        "activation/<str:token>/",
        views.ActivationEmailApiView.as_view(),
        name="activation",
    ),
    path(
        "activation-resend/",
        views.ActivationEmailApiView.as_view(),
        name="activation-resend",
    ),
]
