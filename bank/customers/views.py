from rest_framework import viewsets, status
from rest_framework.response import Response
from .filters import CustomerFilter
from .services import CustomerService
from .serializers import CustomerGetSerializer, CustomerCreateSerializer


class CustomerViewSet(viewsets.ViewSet):
    filterset_class = CustomerFilter
    lookup_field = 'person__identificationNumber'
    lookup_url_kwarg = 'identificationNumber'

    def list(self, request):
        customer_filter = self.filterset_class(request.GET, queryset=CustomerService.get_all_customers())
        serializer = CustomerGetSerializer(customer_filter.qs, many=True)
        return Response(serializer.data)

    def create(self, request):
        serializer = CustomerCreateSerializer(data=request.data)
        if serializer.is_valid():
            CustomerService.create_customer(serializer.validated_data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, identificationNumber=None):
        customer = CustomerService.get_customer_by_identification_number(identificationNumber)
        serializer = CustomerGetSerializer(customer)
        return Response(serializer.data)

    def update(self, request, identificationNumber=None):
        customer = CustomerService.get_customer_by_identification_number(identificationNumber)
        serializer = CustomerCreateSerializer(customer, data=request.data)
        if serializer.is_valid():
            CustomerService.update_customer(customer, serializer.validated_data)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def partial_update(self, request, identificationNumber=None):
        customer = CustomerService.get_customer_by_identification_number(identificationNumber)
        serializer = CustomerCreateSerializer(customer, data=request.data, partial=True)
        if serializer.is_valid():
            CustomerService.update_customer(customer, serializer.validated_data)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, identificationNumber=None):
        customer = CustomerService.get_customer_by_identification_number(identificationNumber)
        customer.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
