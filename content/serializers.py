# content/serializers.py
from rest_framework import serializers
from .models import ContentItem, Event, Gallery, GalleryImage, Ministry, ContentCategory, ScriptureReading

class ContentCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentCategory
        fields = ['id', 'name', 'slug', 'description', 'icon', 'parent']

class ContentItemSerializer(serializers.ModelSerializer):
    thumbnail_url = serializers.SerializerMethodField()
    local_video_url = serializers.SerializerMethodField()
    audio_url = serializers.SerializerMethodField()
    pdf_url = serializers.SerializerMethodField()
    categories_data = ContentCategorySerializer(source='categories', many=True, read_only=True)
    
    class Meta:
        model = ContentItem
        fields = [
            'id', 'title', 'title_ch', 'description', 'description_ch', 'content_type',
            'youtube_url', 'youtube_video_id', 'thumbnail_url', 'local_video_url',
            'audio_url', 'pdf_url', 'pdf_category', 'author', 'publication_date',
            'duration', 'speaker', 'bible_verses', 'tags', 'is_downloadable',
            'view_count', 'download_count', 'categories_data', 'featured', 'publish_date'
        ]
    
    def get_thumbnail_url(self, obj):
        if obj.thumbnail:
            return obj.thumbnail.url
        if obj.youtube_video_id:
            return f"https://img.youtube.com/vi/{obj.youtube_video_id}/maxresdefault.jpg"
        return None
    
    def get_local_video_url(self, obj):
        if obj.local_video:
            return obj.local_video.url
        return None
    
    def get_audio_url(self, obj):
        if obj.audio_file:
            return obj.audio_file.url
        return None
    
    def get_pdf_url(self, obj):
        if obj.pdf_file:
            return obj.pdf_file.url
        return None

class EventSerializer(serializers.ModelSerializer):
    is_upcoming = serializers.ReadOnlyField()
    
    class Meta:
        model = Event
        fields = [
            'id', 'title', 'title_ch', 'description', 'description_ch',
            'event_date', 'end_date', 'location', 'location_link',
            'is_virtual', 'virtual_link', 'featured_image', 'is_featured', 'is_upcoming'
        ]

class GalleryImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = GalleryImage
        fields = ['id', 'image_url', 'caption', 'caption_ch', 'order']
    
    def get_image_url(self, obj):
        return obj.image.url

class GallerySerializer(serializers.ModelSerializer):
    images = GalleryImageSerializer(many=True, read_only=True)
    cover_image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Gallery
        fields = ['id', 'title', 'title_ch', 'description', 'cover_image_url', 'event_date', 'images']
    
    def get_cover_image_url(self, obj):
        if obj.cover_image:
            return obj.cover_image.url
        return None

class MinistrySerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Ministry
        fields = [
            'id', 'name', 'name_ch', 'description', 'description_ch',
            'leader', 'leader_contact', 'meeting_day', 'meeting_time',
            'icon', 'image_url', 'order'
        ]
    
    def get_image_url(self, obj):
        if obj.image:
            return obj.image.url
        return None

class ScriptureReadingSerializer(serializers.ModelSerializer):
    created_by_name = serializers.SerializerMethodField()
    updated_by_name = serializers.SerializerMethodField()
    
    class Meta:
        model = ScriptureReading
        fields = [
            'id', 'date', 'title', 'bible_verse', 'spirit_of_prophecy',
            'created_at', 'updated_at', 'created_by_name', 'updated_by_name'
        ]
    
    def get_created_by_name(self, obj):
        return obj.created_by.get_full_name() or obj.created_by.username if obj.created_by else None
    
    def get_updated_by_name(self, obj):
        return obj.updated_by.get_full_name() or obj.updated_by.username if obj.updated_by else None