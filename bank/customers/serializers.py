from rest_framework import serializers
from .models import Person, Customer

class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields = [
            'name',
            'address',
            'gender',
            'phone',
            'identificationNumber',
        ]

class CustomerCreateSerializer(serializers.ModelSerializer):
    person = PersonSerializer()
    ##POST OPERATION
    class Meta:
        model = Customer
        fields = [
            'state',
            'password',
            'person',
        ]

    def create(self, validated_data):
        person_data = validated_data.pop('person')
        person = Person.objects.create(**person_data)
        customer = Customer.objects.create(person=person, **validated_data)
        return customer

    def update(self, instance, validated_data):
        person_data = validated_data.pop('person', None)
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        if person_data:
            person = instance.person
            for field, value in person_data.items():
                if field == 'identificationNumber':
                    continue
                setattr(person, field, value)
            person.save()

        return instance


class CustomerGetSerializer(serializers.ModelSerializer):
    customerName = serializers.CharField(source='person.name', read_only=True)
    phone = serializers.CharField(source='person.phone', read_only=True)
    address = serializers.CharField(source='person.address', read_only=True)
    identificationNumber = serializers.CharField(source='person.identificationNumber', read_only=True)

    ##POST OPERATION
    class Meta:
        model = Customer
        fields = [
            'id',
            'state',
            'customerName',
            'phone',
            'address',
            'identificationNumber',
        ]
