from apps.maintenance.models import MaintenanceRequest
from django.db.models import Count, Q
from django.utils import timezone
import time

def run():
    # Setup some test data
    if MaintenanceRequest.objects.count() == 0:
        print("Adding test data...")
        from apps.users.models import User
        from apps.properties.models import Property
        user = User.objects.first()
        if not user:
            user = User.objects.create(email='test@example.com', username='test')
        prop = Property.objects.first()
        if not prop:
            prop = Property.objects.create(name='Test Prop')

        for i in range(100):
            MaintenanceRequest.objects.create(
                title=f'Test {i}',
                status='open' if i % 3 == 0 else 'in_progress' if i % 3 == 1 else 'completed',
                priority='urgent' if i % 4 == 0 else 'high',
                reported_by=user,
                property=prop
            )

    print("Current implementation:")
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

    print("\nOptimized implementation:")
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
