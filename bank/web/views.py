from customers.services import CustomerService
from customers.serializers import CustomerGetSerializer
from django.shortcuts import render, redirect
from .forms import CustomerForm, PersonForm


def customer_list(request):
    customers_qs = CustomerService.get_all_customers()
    customers = CustomerGetSerializer(customers_qs, many=True).data
    return render(request, 'customer_list.html', {'customers': customers})


def customer_detail(request, identification):
    try:
        customer_obj = CustomerService.get_customer_by_identification_number(identification)
        customer = CustomerGetSerializer(customer_obj).data
    except Exception:
        return render(request, '404.html')

    return render(
        request,
        'customer_detail.html',
        {'customer': customer}
    )


def customer_create(request):
    if request.method == 'POST':
        customer_form = CustomerForm(request.POST)
        person_form = PersonForm(request.POST)

        if customer_form.is_valid() and person_form.is_valid():
            payload = {
                "state": customer_form.cleaned_data['state'],
                "password": customer_form.cleaned_data['password'],
                "person": person_form.cleaned_data
            }

            CustomerService.create_customer(payload)
            return redirect('customer_list')

    else:
        customer_form = CustomerForm()
        person_form = PersonForm()

    return render(
        request,
        'customer_form.html',
        {
            'customer_form': customer_form,
            'person_form': person_form
        }
    )

def customer_edit(request, identification):
    if request.method == 'POST':
        payload = {
            "state": request.POST.get('state') == 'on',
            "password": request.POST.get('password'),
            "person": {
                "name": request.POST.get('name'),
                "address": request.POST.get('address'),
                "phone": request.POST.get('phone'),
                "gender": request.POST.get('gender'),
            }
        }
        customer = CustomerService.get_customer_by_identification_number(identification)
        CustomerService.update_customer(customer, payload)

        return redirect('customer_detail', identification=identification)

    try:
        customer_obj = CustomerService.get_customer_by_identification_number(identification)
        customer = CustomerGetSerializer(customer_obj).data
    except Exception:
        return render(request, '404.html')


    return render(
        request,
        'customer_edit.html',
        {'customer': customer}
    )
