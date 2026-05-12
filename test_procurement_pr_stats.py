from apps.procurement.models import PurchaseRequisition
from django.db.models import Count, Q, Sum
import time

def run():
    print("Current implementation (PurchaseRequisition stats):")
    start = time.time()
    for _ in range(100):
        queryset = PurchaseRequisition.objects.all()
        stats = {
            'total': queryset.count(),
            'draft': queryset.filter(status='draft').count(),
            'pending_approval': queryset.filter(status='pending_approval').count(),
            'approved': queryset.filter(status='approved').count(),
            'rejected': queryset.filter(status='rejected').count(),
            'converted_to_po': queryset.filter(status='converted_to_po').count(),
            'totalValue': queryset.aggregate(total=Sum('total_estimated_amount'))['total'] or 0,
        }
    print(f"Current: {time.time() - start:.4f}s")

    print("\nOptimized implementation (PurchaseRequisition stats):")
    start = time.time()
    for _ in range(100):
        queryset = PurchaseRequisition.objects.all()
        agg_stats = queryset.aggregate(
            total=Count('id'),
            draft=Count('id', filter=Q(status='draft')),
            pending_approval=Count('id', filter=Q(status='pending_approval')),
            approved=Count('id', filter=Q(status='approved')),
            rejected=Count('id', filter=Q(status='rejected')),
            converted_to_po=Count('id', filter=Q(status='converted_to_po')),
            totalValue=Sum('total_estimated_amount')
        )
        stats = {
            'total': agg_stats['total'],
            'draft': agg_stats['draft'],
            'pending_approval': agg_stats['pending_approval'],
            'approved': agg_stats['approved'],
            'rejected': agg_stats['rejected'],
            'converted_to_po': agg_stats['converted_to_po'],
            'totalValue': agg_stats['totalValue'] or 0,
        }
    print(f"Optimized: {time.time() - start:.4f}s")

run()
