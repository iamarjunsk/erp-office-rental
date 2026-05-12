from apps.assets.models import Asset
from django.db.models import Count, Q, Sum
from datetime import date
import time

def run():
    print("Current implementation (Asset stats):")
    start = time.time()
    for _ in range(100):
        total = Asset.objects.count()
        active = Asset.objects.filter(status='active').count()
        in_maintenance = Asset.objects.filter(status='in_maintenance').count()
        disposed = Asset.objects.filter(status='disposed').count()

        total_value = Asset.objects.filter(status='active').aggregate(
            total=Sum('purchase_price')
        )['total'] or 0

        under_warranty = Asset.objects.filter(
            warranty_expiry__gte=date.today()
        ).count()
        warranty_expired = Asset.objects.filter(
            warranty_expiry__lt=date.today()
        ).count()

        maintenance_due = Asset.objects.filter(
            next_maintenance_date__lte=date.today(),
            status='active'
        ).count()
    print(f"Current: {time.time() - start:.4f}s")

    print("\nOptimized implementation (Asset stats):")
    start = time.time()
    for _ in range(100):
        today = date.today()
        agg_stats = Asset.objects.aggregate(
            total=Count('id'),
            active=Count('id', filter=Q(status='active')),
            in_maintenance=Count('id', filter=Q(status='in_maintenance')),
            disposed=Count('id', filter=Q(status='disposed')),
            total_value=Sum('purchase_price', filter=Q(status='active')),
            under_warranty=Count('id', filter=Q(warranty_expiry__gte=today)),
            warranty_expired=Count('id', filter=Q(warranty_expiry__lt=today)),
            maintenance_due=Count('id', filter=Q(next_maintenance_date__lte=today, status='active'))
        )
    print(f"Optimized: {time.time() - start:.4f}s")

run()
