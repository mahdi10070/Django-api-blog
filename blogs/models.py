from django.db import models
from django.urls import reverse
from django.utils.text import slugify


# Create your models here.
class Blog(models.Model):
    author = models.ForeignKey(
        "accounts.UserProfile",
        on_delete=models.CASCADE,
        verbose_name="نویسنده مقاله",
    )
    title = models.CharField(max_length=100, verbose_name="عنوان مقاله")
    description = models.TextField(verbose_name="توضیحات کوتاه مقاله")
    category = models.ForeignKey(
        "Category",
        on_delete=models.CASCADE,
        verbose_name="دسته بندی",
        related_name="blog",
        blank=True,
        null=True,
    )
    content = models.TextField(verbose_name="متن مقاله")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    slug = models.SlugField(
        unique=True, verbose_name="آدرس", blank=True, null=True
    )

    def __str__(self):
        return self.title

    def get_absolute_api_url(self):
        return reverse("api:blogs-detail", kwargs={"slug": self.slug})

    def short_content(self):
        return f"{self.content[:30]}..."

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        super(Blog, self).save(*args, **kwargs)

    class Meta:
        verbose_name = "مقاله"
        verbose_name_plural = "مقالات"


class Category(models.Model):
    title = models.CharField(max_length=100, verbose_name="عنوان دسته بندی")
    slug = models.SlugField(unique=True, verbose_name="آدرس")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        super(Category, self).save(*args, **kwargs)

    class Meta:
        verbose_name_plural = "دسته بندی ها"
        verbose_name = "دسته بندی"
