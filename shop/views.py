from django.shortcuts import render
from .models import Watch

def base_page(request):
    return render(request, 'base.html')

def home_page(request):
    watches = Watch.objects.all()
    return render(request, 'home.html', {'watches': watches})

def men_page(request):
    watches = Watch.objects.filter(category='Men')
    return render(request, 'men.html', {'watches': watches}) # men.html link kiya

def women_page(request):
    watches = Watch.objects.filter(category='Women')
    return render(request, 'women.html', {'watches': watches}) # women.html link kiya

def couple_page(request):
    watches = Watch.objects.filter(category='Couple')
    return render(request, 'couple.html', {'watches': watches}) # couple.html link kiya

def about_page(request):
    return render(request, 'about.html')

def contact_page(request):
    return render(request, 'contact.html')

def cart_page(request):
    # For demo total price calculation
    cart_items = [
        {'name': 'Luxury Gold Watch', 'price': 50000, 'qty': 1},
    ]
    total = sum(item['price'] for item in cart_items)
    return render(request, 'cart.html', {'cart_items': cart_items, 'total': total})

from django.shortcuts import render

# DATA WITH WORKING LINKS
WATCHES = [
    {'name': 'Rolex Sky-Dweller', 'cat': 'men', 'p': '32,00,000', 'r': 5, 'stock': True, 'img': 'https://images.unsplash.com/photo-1547996160-81dfa63595aa?w=800'},
    {'name': 'Patek Philippe Nautilus', 'cat': 'men', 'p': '55,00,000', 'r': 4.9, 'stock': True, 'img': 'https://images.unsplash.com/photo-1614164185128-e4ec99c436d7?w=800'},
    {'name': 'Cartier Panthère', 'cat': 'women', 'p': '12,00,000', 'r': 4.8, 'stock': True, 'img': 'https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=800'},
    {'name': 'Audemars Piguet Royal Oak', 'cat': 'women', 'p': '28,00,000', 'r': 4.7, 'stock': False, 'img': 'https://images.unsplash.com/photo-1539533018447-63fcce2678e3?w=800'},
    {'name': 'The Sovereign Set', 'cat': 'couple', 'p': '45,00,000', 'r': 5, 'stock': True, 'img': 'https://images.unsplash.com/photo-1622434641406-a158123450f9?w=800'},
]

def base_page(request):
    return render(request, 'base.html')

def home(request):
    return render(request, 'men.html', {'watches': WATCHES})

def men(request):
    data = [w for w in WATCHES if w['cat'] == 'men']
    return render(request, 'men.html', {'watches': data})

def women(request):
    data = [w for w in WATCHES if w['cat'] == 'women']
    return render(request, 'men.html', {'watches': data})


def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')