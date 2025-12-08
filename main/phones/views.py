from django.shortcuts import render, redirect

from phones.models import Phone


def index(request):
    return redirect('catalog')


def show_catalog(request):
    template = 'catalog.html'
    phone_all = Phone.objects.all()
    sort_page = request.GET.get('sort')
    if sort_page == 'max_price':
        phone_all = phone_all.order_by('-price')
    elif sort_page == 'min_price':
        phone_all = phone_all.order_by('price')
    elif sort_page == 'name':
        phone_all = phone_all.order_by('name')

    context = {'phones': phone_all}

    return render(request, template, context)


def show_product(request, slug):
    template = 'product.html'
    phone = Phone.objects.filter(slug=slug).first()
    context = {'phone': phone}
    return render(request, template, context)