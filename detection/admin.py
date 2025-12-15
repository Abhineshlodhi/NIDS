from django.contrib import admin
from .models import UploadedTrafficFile, DetectionResult, MLModelMetadata

@admin.register(UploadedTrafficFile)
class UploadedTrafficFileAdmin(admin.ModelAdmin):
    list_display = ('id', 'file', 'uploaded_by', 'uploaded_at', 'processed')
    list_filter = ('processed', 'uploaded_at')
    search_fields = ('description', 'file')
    readonly_fields = ('uploaded_at',)

@admin.register(DetectionResult)
class DetectionResultAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'source_ip', 'destination_ip', 'protocol', 'prediction', 'confidence', 'is_malicious')
    list_filter = ('is_malicious', 'prediction', 'protocol', 'timestamp')
    search_fields = ('source_ip', 'destination_ip')
    ordering = ('-timestamp',)

@admin.register(MLModelMetadata)
class MLModelMetadataAdmin(admin.ModelAdmin):
    list_display = ('model_name', 'version', 'accuracy', 'created_at', 'active')
    list_filter = ('active', 'model_name')
    list_editable = ('active',)
