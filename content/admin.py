# content/admin.py
from django.contrib import admin
from django.utils.html import format_html
from .models import ContentItem, Event, Gallery, GalleryImage, Ministry, ContentCategory, ScriptureReading

class GalleryImageInline(admin.TabularInline):
    model = GalleryImage
    extra = 3
    fields = ['image', 'caption', 'caption_ch', 'order']

@admin.register(ContentCategory)
class ContentCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'slug', 'parent']
    list_filter = ['parent']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(ContentItem)
class ContentItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'content_type', 'speaker', 'publish_date', 'view_count', 'download_count', 'featured']
    list_filter = ['content_type', 'featured', 'pdf_category', 'is_active', 'publish_date']
    search_fields = ['title', 'description', 'speaker', 'author', 'tags']
    readonly_fields = ['view_count', 'download_count', 'created_at', 'updated_at', 'publish_date']
    list_editable = ['featured']
    list_per_page = 25
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'title_ch', 'description', 'description_ch', 'content_type')
        }),
        ('Media Content', {
            'fields': ('youtube_url', 'local_video', 'audio_file', 'pdf_file', 'thumbnail')
        }),
        ('Literature Details', {
            'fields': ('pdf_category', 'author', 'publication_date'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('duration', 'speaker', 'bible_verses', 'tags', 'categories', 'featured', 'is_active')
        }),
        ('Statistics', {
            'fields': ('view_count', 'download_count', 'is_downloadable'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        obj.updated_by = request.user
        super().save_model(request, obj, form, change)

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'event_date', 'end_date', 'location', 'is_virtual', 'is_featured']
    list_filter = ['is_virtual', 'is_featured', 'event_date']
    search_fields = ['title', 'description', 'location']
    date_hierarchy = 'event_date'
    
    fieldsets = (
        ('Event Information', {
            'fields': ('title', 'title_ch', 'description', 'description_ch')
        }),
        ('Date & Location', {
            'fields': ('event_date', 'end_date', 'location', 'location_link')
        }),
        ('Virtual Options', {
            'fields': ('is_virtual', 'virtual_link'),
            'classes': ('collapse',)
        }),
        ('Display Options', {
            'fields': ('featured_image', 'is_featured', 'is_active')
        }),
    )

@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'event_date', 'created_at', 'image_count']
    list_filter = ['event_date', 'created_at']
    search_fields = ['title', 'description']
    inlines = [GalleryImageInline]
    
    def image_count(self, obj):
        return obj.images.count()
    image_count.short_description = "Number of Images"

@admin.register(Ministry)
class MinistryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'leader', 'meeting_day', 'meeting_time', 'order', 'is_active']
    list_editable = ['order']
    list_filter = ['is_active', 'meeting_day']
    search_fields = ['name', 'description', 'leader']
    ordering = ['order', 'name']

@admin.register(ScriptureReading)
class ScriptureReadingAdmin(admin.ModelAdmin):
    list_display = ['date', 'title', 'get_bible_preview', 'created_at']
    list_filter = ['date', 'created_at']
    search_fields = ['title', 'bible_verse', 'spirit_of_prophecy']
    date_hierarchy = 'date'
    readonly_fields = ['created_at', 'updated_at', 'created_by', 'updated_by']
    
    fieldsets = (
        ('Reading Information', {
            'fields': ('date', 'title')
        }),
        ('Scripture Content', {
            'fields': ('bible_verse',),
            'description': 'Enter the full Bible verse text'
        }),
        ('Spirit of Prophecy', {
            'fields': ('spirit_of_prophecy',),
            'description': 'Enter the related Spirit of Prophecy/EGW text'
        }),
        ('System Information', {
            'fields': ('created_at', 'updated_at', 'created_by', 'updated_by'),
            'classes': ('collapse',)
        }),
    )
    
    def get_bible_preview(self, obj):
        if len(obj.bible_verse) > 100:
            return obj.bible_verse[:100] + '...'
        return obj.bible_verse
    get_bible_preview.short_description = "Bible Verse Preview"
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        obj.updated_by = request.user
        super().save_model(request, obj, form, change)