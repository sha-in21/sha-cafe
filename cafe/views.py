from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def menu(request):
    return render(request, 'menu.html')

def about(request):
    return render(request, 'about.html')

def order(request):

    selected_item = request.GET.get("item", "")

    context = {
        "selected_item": selected_item
    }

    return render(request, "order.html", context)

def gallery(request):
    return render(request, 'gallery.html')

def contact(request):
    return render(request, 'contact.html')

