import django_filters
from .models import Customer


class CustomerFilter(django_filters.FilterSet):

    # Customer fields
    state = django_filters.BooleanFilter(field_name='state')

    # Person fields (relación 1–1)
    gender = django_filters.CharFilter(
        field_name='person__gender',
        lookup_expr='iexact'
    )

    class Meta:
        model = Customer
        fields = [
            'state',
            'gender',
        ]