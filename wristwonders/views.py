from django.shortcuts import get_object_or_404,render,redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth import authenticate
from Data_app.models import Product,Brand,Baners, Customer,Query,Cart,Order
from django.db.models import Q
from django.http import JsonResponse
def homepage(request):
    products = Product.get_all_products().filter(is_featured=True)
    baners = Baners.get_all_baners().filter(home_page=True)
    # Default values if user is not logged in
    phone_number = None
    name = None
    if request.session.get('phone_number'):
        phone_number = request.session['phone_number']
        customer = Customer.objects.filter(phone_number=phone_number).first()
        if customer:
            name = customer.name
    data = {
        'Products': products,
        'baners': baners,
        'phone_number': phone_number,
        'name': name,
    }
    return render(request, 'home.html', data)

def smartpage(request):
    brandID = request.GET.get('brand')
    products = Product.get_all_products().filter(smart=True)
    if brandID:
        products = products.filter(brand_id=brandID)  
    baners= Baners.get_all_baners().filter(smart_watches=True)
    brand = Brand.get_all_products_brands()
    data={
        'Products':products,
        'Brand':brand,
        'baners':baners,    
    }
    return render(request, 'Smart .html',data)
def analogpage(request):
   brandID = request.GET.get('brand')
   products = Product.get_all_products().filter(analog=True)
   if brandID:
        products = products.filter(brand_id=brandID)  
   baners= Baners.get_all_baners().filter(analog_watches=True)
   brand = Brand.get_all_products_brands()
   data={
        'Products':products,
        'Brand':brand,
        'baners':baners,    
    }
   return render(request, 'analog.html',data)

def kidspage(request):
    products = Product.get_all_products().filter(kid=True)
    return render(request, 'kids.html',{'Products': products,})
def menspage(request):
    products = Product.get_all_products().filter(men=True)
    data ={
    'Products': products,
    }
    return render(request, 'Mens.html',data)
def womenspage(request):
    products = Product.get_all_products().filter(women=True)
    data ={
    'Products': products,
    }
    return render(request, 'Womens.html',data)
def loginpage(request):
    if request.method == 'GET':
        return render(request, 'log-in.html')
    else:
        phone_number=request.POST.get('phone_number')
        error_message=None
        value={'phone_number':phone_number}
        customer=Customer.objects.filter(phone_number=request.POST["phone_number"])
        if customer:
            request.session['phone_number']=phone_number
            return redirect('home')
        else:
            error_message="mobile number is invalid"
            data={
                'value':value,
                'error':error_message
            }
        return render(request,'log-in.html',data)


def signuppage(request):
    if request.method =='GET':
        return render(request,'sign up.html')
    else:
       postData=request.POST
       name=postData.get('name')
       phone=postData.get('phone')
       error_message=None
       value={'name': name,
               'phone': phone}
       customer=Customer(name=name,
                        phone_number=phone)
    if not name:
           error_message = "Name is Required"
    elif not phone: 
           error_message="Mobile number is Required"
    elif len(phone)<10:
           error_message = "Mobile number must be 10 digit long"
    elif customer.isExists():
        error_message="Mobile Number Already Exists"

    if not error_message:
        messages.success(request,'Congradulation !!Register Successfully !!')
        customer.register()
        return redirect('sign-up')
    else:
        data={'error':error_message,
              'value':value}
        return render(request,'sign up.html',data)

def querypage(request):
    if request.method =='GET':
        return render(request,'query.html')
    else:
       postData=request.POST
       email=postData.get('email')
       phone=postData.get('phone')
       message=postData.get('message')
       error_message=None
       value={'email': email,
               'phone': phone,
               'message':message}
       customer=Query(email=email,
                        phone_number=phone,message=message)
    if not email:
           error_message = "Email is Required"
    elif not phone: 
           error_message="Mobile number is Required"
    elif len(phone)<10:
           error_message = "Mobile number must be 10 digit long"
    elif not message:
           error_message = "Please Enter Your Message"
    

    if not error_message:
        messages.success(request,'ThankYou !!We will contact you  !!')
        customer.register()
        return redirect('query')
    else:
        data={'error':error_message,
              'value':value}
        return render(request, 'query.HTML',data)

def add_to_cart(request):
    phone_number = request.session['phone_number']
    product_id = request.GET.get('prod_id')
    product_name = Product.objects.get(id=product_id)
    product= Product.objects.filter(id=product_id)
    for p in product:
        image=p.image
        price=p.price
        Cart(phone_number=phone_number,product=product_name,image=image,price=price).save()
        return redirect(f'/detailpage/{product_id}')

def detailpage(request,pk):
    totalitem= 0
    product=Product.objects.get(pk=pk)
    item_already_in_cart = False
    if request.session.has_key('phone_number'):
        phone_number=request.session['phone_number']
        totalitem = Cart.objects.filter(phone_number=phone_number).count()
        item_already_in_cart= Cart.objects.filter(Q(product=product.id) & Q(phone_number=phone_number)).exists()
        customer= Customer.objects.filter(phone_number=phone_number)
        for c in customer:
            name=c.name
        data={
            'product':product,
            'item_already_in_cart':item_already_in_cart,
            'name':name,
            'totalitem':totalitem,
        }
        return render(request, 'detailpage.html',data)

def logout(request):
    if request.session.has_key('phone_number'):
       del request.session["phone_number"]
       return redirect('home')
    else:
        return redirect('home')

def cart_total_items(request):
    totalitem = 0
    if request.session.get('phone_number'):
        phone_number = request.session['phone_number']
        totalitem = Cart.objects.filter(phone_number=phone_number).count()
    return {'totalitem': totalitem}
 
def cart(request):
    if not request.session.get('phone_number'):
        return redirect('login')  # Redirect to login if not logged in

    phone_number = request.session['phone_number']
    customer = Customer.objects.filter(phone_number=phone_number).first()
    cart_items = Cart.objects.filter(phone_number=phone_number)

    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    totalitem = cart_items.count()

    context = {
        'name': customer.name if customer else '',
        'totalitem': totalitem,
        'cart': cart_items,
        'subtotal': subtotal,
    }

    return render(request, 'cart.html', context)


def checkout(request):
    # Check if user is logged in
    if not request.session.get('phone_number'):
        return redirect('login')  # Redirect to login page if not logged in

    phone_number = request.session['phone_number']
    cart_items = Cart.objects.filter(phone_number=phone_number)
    payment_mode = request.POST.get('payment_mode')
    # Calculate total amount
    total_amount = sum(item.product.price * item.quantity for item in cart_items)

    if request.method == "POST":
        address = request.POST.get('address')
        # Process order here
        for item in cart_items:
            Order.objects.create(
                phone_number=phone_number,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price,
                address=address,
                payment_mode=payment_mode,
            )

        # Clear cart after order
        cart_items.delete()
        messages.success(request, "Your order has been placed successfully!")
        return redirect('checkout')  # Redirect to checkout page after placing the order

    context = {
        'cart_items': cart_items,
        'total_amount': total_amount,
    }
    return render(request, 'checkout.html', context)

def plus_cart(request):
    if request.method == 'GET':
        prod_id = request.GET['prod_id']
        phone = request.session['phone_number']
        cart = Cart.objects.get(product=prod_id, phone_number=phone)
        cart.quantity += 1
        cart.save()
        return JsonResponse({'quantity': cart.quantity})

def minus_cart(request):
    if request.method == 'GET':
        prod_id = request.GET['prod_id']
        phone = request.session['phone_number']
        cart = Cart.objects.get(product=prod_id, phone_number=phone)
        if cart.quantity > 1:
            cart.quantity -= 1
            cart.save()
        return JsonResponse({'quantity': cart.quantity})

def remove_cart(request):
    if request.method == 'GET':
        prod_id = request.GET['prod_id']
        phone = request.session['phone_number']
        Cart.objects.filter(product=prod_id, phone_number=phone).delete()
        return JsonResponse({'status': 'success'})
