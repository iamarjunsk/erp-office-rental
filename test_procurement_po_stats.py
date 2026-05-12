from apps.procurement.models import PurchaseOrder
from django.db.models import Count, Q, Sum
import time

def run():
    print("Current implementation (PurchaseOrder stats):")
    start = time.time()
    for _ in range(100):
        queryset = PurchaseOrder.objects.all()
        stats = {
            'total': queryset.count(),
            'draft': queryset.filter(status='draft').count(),
            'sent': queryset.filter(status='sent').count(),
            'acknowledged': queryset.filter(status='acknowledged').count(),
            'partially_received': queryset.filter(status='partially_received').count(),
            'received': queryset.filter(status='received').count(),
            'totalValue': queryset.aggregate(total=Sum('total_amount'))['total'] or 0,
        }
    print(f"Current: {time.time() - start:.4f}s")

    print("\nOptimized implementation (PurchaseOrder stats):")
    start = time.time()
    for _ in range(100):
        queryset = PurchaseOrder.objects.all()
        agg_stats = queryset.aggregate(
            total=Count('id'),
            draft=Count('id', filter=Q(status='draft')),
            sent=Count('id', filter=Q(status='sent')),
            acknowledged=Count('id', filter=Q(status='acknowledged')),
            partially_received=Count('id', filter=Q(status='partially_received')),
            received=Count('id', filter=Q(status='received')),
            totalValue=Sum('total_amount')
        )
        stats = {
            'total': agg_stats['total'],
            'draft': agg_stats['draft'],
            'sent': agg_stats['sent'],
            'acknowledged': agg_stats['acknowledged'],
            'partially_received': agg_stats['partially_received'],
            'received': agg_stats['received'],
            'totalValue': agg_stats['totalValue'] or 0,
        }
    print(f"Optimized: {time.time() - start:.4f}s")

run()
