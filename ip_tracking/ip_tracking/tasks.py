from celery import shared_task
from django.utils.timezone import now, timedelta
from django.db.models import Count

from .models import RequestLog, SuspiciousIP

SENSITIVE_PATHS = ['/admin', '/login']
REQUEST_THRESHOLD = 100  # requests per hour


@shared_task
def detect_anomalous_ips():
    """
    Flags IPs that:
    - Exceed 100 requests per hour
    - Access sensitive paths
    Runs hourly via Celery beat
    """
    one_hour_ago = now() - timedelta(hours=1)

    # 🔍 High request volume detection
    high_volume_ips = (
        RequestLog.objects
        .filter(timestamp__gte=one_hour_ago)
        .values('ip_address')
        .annotate(request_count=Count('id'))
        .filter(request_count__gt=REQUEST_THRESHOLD)
    )

    for entry in high_volume_ips:
        ip = entry['ip_address']
        reason = f"Exceeded {REQUEST_THRESHOLD} requests/hour"

        SuspiciousIP.objects.get_or_create(
            ip_address=ip,
            defaults={'reason': reason}
        )

    # 🔐 Sensitive path access detection
    sensitive_access_logs = RequestLog.objects.filter(
        timestamp__gte=one_hour_ago,
        path__in=SENSITIVE_PATHS
    ).values_list('ip_address', flat=True).distinct()

    for ip in sensitive_access_logs:
        reason = "Accessed sensitive paths"

        SuspiciousIP.objects.get_or_create(
            ip_address=ip,
            defaults={'reason': reason}
        )
