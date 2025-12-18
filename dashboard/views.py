from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from detection.models import DetectionResult, UploadedTrafficFile, MLModelMetadata
from alerts.models import AlertLog
from django.utils import timezone
from datetime import timedelta

@login_required
def dashboard_home(request):
    # Summary Stats
    total_files = UploadedTrafficFile.objects.filter(uploaded_by=request.user).count()
    total_packets = DetectionResult.objects.filter(traffic_file__uploaded_by=request.user).count()
    total_attacks = DetectionResult.objects.filter(traffic_file__uploaded_by=request.user, is_malicious=True).count()
    
    # Calculate Percentages
    if total_packets > 0:
        suspicious_traffic = DetectionResult.objects.filter(
            traffic_file__uploaded_by=request.user, 
            is_malicious=False, 
            confidence__lt=0.8
        ).count() # Assuming low confidence normal is "suspicious" for demo, or based on specific label
        # Ideally "Suspicious" comes from a specific label, but let's use a proxy or just "Malicious" %
        
        malicious_percent = round((total_attacks / total_packets) * 100, 1)
        normal_percent = round(100 - malicious_percent, 1)
        suspicious_percent = 0 # Placeholder if no specific class
    else:
        malicious_percent = 0
        normal_percent = 0
        suspicious_percent = 0

    total_alerts = AlertLog.objects.count()

    # System Health (Mocked for Demo - usually requires psutil)
    # import psutil
    # cpu_usage = psutil.cpu_percent()
    # ram_usage = psutil.virtual_memory().percent
    system_health = {
        'cpu': 12, # Mock value
        'memory': 45, # Mock value
        'status': 'Healthy'
    }

    # Model Status
    active_model = MLModelMetadata.objects.filter(active=True).first()

    # Attack Distribution (Pie Chart)
    attack_distribution = DetectionResult.objects.filter(
        traffic_file__uploaded_by=request.user, is_malicious=True
    ).values('prediction').annotate(count=Count('prediction')).order_by('-count')
    
    attack_labels = [item['prediction'] for item in attack_distribution]
    attack_data = [item['count'] for item in attack_distribution]

    # Recent Activity (Line Chart - Last 7 days)
    last_7_days = timezone.now() - timedelta(days=7)
    daily_activity = DetectionResult.objects.filter(
        traffic_file__uploaded_by=request.user, timestamp__gte=last_7_days
    ).extra(select={'day': 'date(timestamp)'}).values('day').annotate(count=Count('id')).order_by('day')
    
    trend_labels = [item['day'] for item in daily_activity]
    trend_data = [item['count'] for item in daily_activity]

    # Recent Alerts
    recent_alerts = AlertLog.objects.all().order_by('-timestamp')[:10]

    context = {
        'total_files': total_files,
        'total_packets': total_packets,
        'total_attacks': total_attacks,
        'malicious_percent': malicious_percent,
        'normal_percent': normal_percent,
        'total_alerts': total_alerts,
        'system_health': system_health,
        'active_model': active_model,
        'attack_labels': attack_labels,
        'attack_data': attack_data,
        'trend_labels': trend_labels,
        'trend_data': trend_data,
        'recent_alerts': recent_alerts
    }
    return render(request, 'dashboard/command_center.html', context)
