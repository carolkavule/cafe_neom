from django.shortcuts import render


from cafe.models import MenuItem


def dashboard1(request):
    menu_items = MenuItem.objects.all()
    return render(request, 'dashboard1/dashboard.html', {'manu_items': menu_items})

