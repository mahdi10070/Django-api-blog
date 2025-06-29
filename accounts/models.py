from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)


class Gender(models.TextChoices):
    MALE = "Male", "مرد"
    FEMALE = "Female", "زن"


# Create your models here.
class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        user = self.model(email=self.normalize_email(email), **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        extra_fields.setdefault("is_verify", True)
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(
        max_length=255, unique=True, verbose_name="نام کاربری(ایمیل)"
    )
    is_verify = models.BooleanField(default=False, verbose_name="تایید")
    is_staff = models.BooleanField(default=False, verbose_name="کارمند")
    is_superuser = models.BooleanField(default=False, verbose_name="مدیر")
    is_active = models.BooleanField(default=False, verbose_name="فعال")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []
    objects = UserManager()

    def __str__(self):
        return self.email


class UserProfile(models.Model):
    user = models.ForeignKey(
        "User",
        on_delete=models.CASCADE,
        verbose_name="کاربر",
        related_name="user_profile",
    )
    first_name = models.CharField(max_length=255, verbose_name="نام کوچک")
    last_name = models.CharField(max_length=255, verbose_name="نام خانوادگی")
    phone_number = models.CharField(max_length=11, verbose_name="شماره تماس")
    gender = models.CharField(choices=Gender.choices, verbose_name="جنسیت")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "پروفایل کاربر"
        verbose_name_plural = "پروفایل کاربران"
