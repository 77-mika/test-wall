from rest_framework import serializers
from .models import Ad


class AdSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    publisher = serializers.ReadOnlyField(source='publisher.username')
    class Meta:
        model = Ad
        fields = "__all__"
        read_only_fields = ['id', 'is_public','date_added']
        extra_kwargs = {
            "image":{"required":False,"write_only":True}
        }
    def get_image_url(self, obj):
        request = self.context.get("request")
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None
    

     
     

class AdDetailSerializer(AdSerializer):
   
    class Meta(AdSerializer.Meta):
        extra_kwargs = {
            "image":{"required":False,"write_only":True},
            "title":{"required":False},
            "caption":{"required":False},
        }
