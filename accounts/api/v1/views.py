from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import (
    UserSerializer,
    CustomAuthTokenSerializer,
    CustomTokenObtainPairSerializer,
    ChangePasswordSerializer,
    ProfileSerializer,
    ResendEmailActivationSerializer,
)
from rest_framework.response import Response
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from ...models import User, UserProfile
from django.shortcuts import get_object_or_404
from django.core.mail import EmailMessage
from rest_framework_simplejwt.tokens import RefreshToken
from weblog.settings import SECRET_KEY
import jwt
from jwt.exceptions import ExpiredSignatureError, InvalidSignatureError


class RegistrationApiView(generics.GenericAPIView):
    serializer_class = UserSerializer

    def get_token_for_user(self, user):
        token = RefreshToken.for_user(user)
        return str(token.access_token)

    def post(self, request, *args, **kwargs):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            email = serializer.data["email"]
            data = {"detail": f"{email} created successfully"}
            user = User.objects.get(email=email)
            token = self.get_token_for_user(user)
            email = EmailMessage(
                f"http://127.0.0.1:8000/accounts/api/v1/activation-email/{token}",
                f"your token is: {token}",
                "mahdi@gmail.com",
                to=[email],
            )
            email.send()
            return Response(data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CustomObtainAuthToken(ObtainAuthToken):
    serializer_class = CustomAuthTokenSerializer

    def post(self, request, *args, **kwargs):
        serializer = CustomAuthTokenSerializer(
            data=request.data, context={"request": request}
        )
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        token, created = Token.objects.get_or_create(user=user)
        return Response(
            {"token": token.key, "email": user.email, "user_id": user.id}
        )


class CustomDiscardAuthToken(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request, *args, **kwargs):
        request.user.auth_token.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


class ChangePasswordApiView(generics.GenericAPIView):
    model = User
    permission_classes = [IsAuthenticated]
    serializer_class = ChangePasswordSerializer

    def get_object(self, queryset=None):
        obj = self.request.user
        return obj

    def put(self, request, *args, **kwargs):
        self.object = self.get_object()
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            # Check old password
            if not self.object.check_password(
                serializer.data.get("old_password")
            ):
                return Response(
                    {"old_password": ["Wrong password."]},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            # set_password also hashes the password that the user will get
            self.object.set_password(serializer.data.get("new_password"))
            self.object.save()
            return Response(
                "dtail : Change Password successfully",
                status=status.HTTP_200_OK,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileApiView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]
    queryset = UserProfile.objects.all()

    def get_object(self, queryset=None):
        queryset = self.get_queryset()
        obj = get_object_or_404(queryset, user=self.request.user)
        return obj


class ActivationEmailApiView(generics.GenericAPIView):

    def get_token_for_user(self, user):
        token = RefreshToken.for_user(user)
        return str(token.access_token)

    def get(self, request, token, *args, **kwargs):
        # decode token for get user id
        try:
            decode_token = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        except ExpiredSignatureError:
            return Response({"details": "your token is expired signature"})
        except InvalidSignatureError:
            return Response({"details": "your token is invalid signature"})
        user = User.objects.get(id=decode_token.get("user_id"))
        if user.is_verify:
            return Response({"details": "your account has verified"})
        else:
            user.is_verify = True
            user.save()
            return Response({"details": "your account verified successful"})


class ResendActivationEmailApiView(generics.GenericAPIView):
    serializer_class = ResendEmailActivationSerializer

    def post(self, request, *args, **kwargs):
        serializer = ResendEmailActivationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        token = self.get_token_for_user(user)
        email = EmailMessage(
            f"http://127.0.0.1:8000/accounts/api/v1/activation-email/{token}",
            f"your token is: {token}",
            "mahdi@gmail.com",
            to=[user.email],
        )
        email.send()
        return Response({"details": "email send again"})

    def get_token_for_user(self, user):
        token = RefreshToken.for_user(user)
        return str(token.access_token)
