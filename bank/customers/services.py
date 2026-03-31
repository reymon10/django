from .models import Customer
from .serializers import CustomerGetSerializer, CustomerCreateSerializer

class CustomerService:

    @staticmethod
    def get_all_customers(filters=None):
        queryset = Customer.objects.select_related('person')
        if filters:
            queryset = filters.filter_queryset(queryset)
        return queryset

    @staticmethod
    def get_customer_by_identification_number(identification_number):
        return Customer.objects.select_related('person').get(person__identificationNumber=identification_number)

    @staticmethod
    def create_customer(data):
        serializer = CustomerCreateSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return serializer.data

    @staticmethod
    def update_customer(customer, data):
        serializer = CustomerCreateSerializer(customer, data=data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return serializer.data

