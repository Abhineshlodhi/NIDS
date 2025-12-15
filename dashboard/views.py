from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from detection.models import DetectionResult, UploadedTrafficFile
from alerts.models import AlertLog
from django.utils import timezone
from datetime import timedelta

@login_required
def dashboard_home(request):
    # Summary Stats
    total_files = UploadedTrafficFile.objects.filter(uploaded_by=request.user).count()
    total_packets = DetectionResult.objects.filter(traffic_file__uploaded_by=request.user).count()
    total_attacks = DetectionResult.objects.filter(traffic_file__uploaded_by=request.user, is_malicious=True).count()
    total_alerts = AlertLog.objects.count() # Alerts are system-wide usually, or filter by user if needed

    # Attack Distribution (Pie Chart)
    attack_distribution = DetectionResult.objects.filter(
        traffic_file__uploaded_by=request.user, is_malicious=True
    ).values('prediction').annotate(count=Count('prediction')).order_by('-count')
    
    attack_labels = [item['prediction'] for item in attack_distribution]
    attack_data = [item['count'] for item in attack_distribution]

    # Recent Activity (Line Chart - Last 7 days)
    # Note: This assumes we have timestamped data spread over days. 
    # For a demo with static CSVs, this might be bunched up. 
    # We'll group by date of detection result creation for simplicity of visualization if timestamp is old.
    
    # Using 'timestamp' from DetectionResult which is auto_now_add=True (creation time)
    # If we want traffic time, we should use the CSV timestamp, but let's stick to system time for "Analysis Activity"
    last_7_days = timezone.now() - timedelta(days=7)
    daily_activity = DetectionResult.objects.filter(
        traffic_file__uploaded_by=request.user, timestamp__gte=last_7_days
    ).extra(select={'day': 'date(timestamp)'}).values('day').annotate(count=Count('id')).order_by('day')
    
    trend_labels = [item['day'] for item in daily_activity]
    trend_data = [item['count'] for item in daily_activity]

    # Recent Alerts
    recent_alerts = AlertLog.objects.all().order_by('-timestamp')[:5]

    context = {
        'total_files': total_files,
        'total_packets': total_packets,
        'total_attacks': total_attacks,
        'total_alerts': total_alerts,
        'attack_labels': attack_labels,
        'attack_data': attack_data,
        'trend_labels': trend_labels,
        'trend_data': trend_data,
        'recent_alerts': recent_alerts
    }
    return render(request, 'dashboard/index.html', context)
