from apps.maintenance.models import MaintenanceRequest
from django.db.models import Count, Q
from django.utils import timezone
import time

def run():
    print("Current implementation (maintenance stats):")
    start = time.time()
    for _ in range(100):
        total = MaintenanceRequest.objects.count()
        open_count = MaintenanceRequest.objects.filter(status='open').count()
        in_progress = MaintenanceRequest.objects.filter(status='in_progress').count()
        completed = MaintenanceRequest.objects.filter(status='completed').count()
        urgent = MaintenanceRequest.objects.filter(priority='urgent', status__in=['open', 'assigned', 'in_progress']).count()
        high = MaintenanceRequest.objects.filter(priority='high', status__in=['open', 'assigned', 'in_progress']).count()
        overdue = MaintenanceRequest.objects.filter(
            scheduled_date__lt=timezone.now().date(),
            status__in=['open', 'assigned', 'in_progress']
        ).count()
    print(f"Current: {time.time() - start:.4f}s")

    print("\nOptimized implementation (maintenance stats):")
    start = time.time()
    for _ in range(100):
        stats = MaintenanceRequest.objects.aggregate(
            total=Count('id'),
            open_count=Count('id', filter=Q(status='open')),
            in_progress=Count('id', filter=Q(status='in_progress')),
            completed=Count('id', filter=Q(status='completed')),
            urgent=Count('id', filter=Q(priority='urgent', status__in=['open', 'assigned', 'in_progress'])),
            high=Count('id', filter=Q(priority='high', status__in=['open', 'assigned', 'in_progress'])),
            overdue=Count('id', filter=Q(scheduled_date__lt=timezone.now().date(), status__in=['open', 'assigned', 'in_progress']))
        )
    print(f"Optimized: {time.time() - start:.4f}s")

run()
