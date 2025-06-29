from rest_framework import serializers

from accounts.models import UserProfile
from ...models import Blog, Category


class CategorySerializer(serializers.ModelSerializer):
    # get_full_url = serializers.SerializerMethodField(method_name= 'get_url')
    class Meta:
        model = Category
        fields = [
            "id",
            "title",
            "slug",
        ]

    def get_url(self, obj):
        request = self.context.get("request")
        return request.build_absolute_uri(obj.slug)


class BlogSerializer(serializers.ModelSerializer):
    summery_content = serializers.ReadOnlyField(
        source="short_content",
    )
    get_absolute_url = serializers.URLField(
        source="get_absolute_api_url", read_only=True
    )
    get_full_url = serializers.SerializerMethodField(method_name="get_url")

    class Meta:
        model = Blog
        fields = [
            "id",
            "author",
            "title",
            "description",
            "content",
            "summery_content",
            "category",
            "get_absolute_url",
            "get_full_url",
        ]

    def get_url(self, obj):
        request = self.context.get("request")
        return request.build_absolute_uri(obj.slug)
        
    def create(self, validated_data):
        request = self.context["request"]
        if not UserProfile.objects.filter(user=request.user).exists():
            raise serializers.ValidationError('user not found, please first login next create blog.')
        else:
            validated_data['author'] = request.user.user_profile.first()
            return super().create(validated_data)


    def to_representation(self, instance):
        request = self.context.get("request")
        rep = super().to_representation(instance)
        rep["category"] = CategorySerializer(
            instance.category, read_only=True
        ).data

        if request.parser_context.get("kwargs").get("slug"):
            rep.pop("id", None)
            rep.pop("get_absolute_url", None)
            rep.pop("get_full_url", None)
            rep.pop("summery_content", None)
        else:
            rep.pop("content")
        return rep
