# Data_app/context_processors.py

from .models import Cart

def cart_total_items(request):
    totalitem = 0
    if request.session.get('phone_number'):
        phone_number = request.session['phone_number']
        totalitem = Cart.objects.filter(phone_number=phone_number).count()
    return {'totalitem': totalitem}
