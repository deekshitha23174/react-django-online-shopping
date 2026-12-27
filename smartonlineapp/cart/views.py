from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST
from .models import Cart, CartItem
from products.models import Products
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK,HTTP_201_CREATED,HTTP_400_BAD_REQUEST
from .serializer import CartItemSerializer,CartItemNormSer
from rest_framework.views import APIView
from django.contrib.auth.models import User 

@login_required
def addtocart(request, pk):
    product = get_object_or_404(Products, pk=pk)

    # Get quantity from form
    qty = int(request.POST.get('qty', 1))

    if qty < 1:
        messages.error(request, "Invalid quantity")
        return redirect('viewcart')

    if qty > product.stock:
        messages.error(request, "Not enough stock available")
        return redirect('viewcart')

    # Get or create user cart
    cart, created = Cart.objects.get_or_create(user=request.user)

    # Check whether product already exists in cart
    cartitem, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': qty}
    )

    if not created:
        cartitem.quantity += qty
        cartitem.save()

    messages.success(request, "Product added to cart successfully!")

    return redirect('viewcart')

@login_required
def checkout(request):
    cart = Cart.objects.filter(user=request.user).first()

    if cart:
        items = CartItem.objects.filter(cart=cart)
    else:
        items = []

    return render(request, 'cart/checkout.html', {'items': items})

@login_required
def viewcart(request):
    cart = Cart.objects.filter(user=request.user).first()

    if cart:
        items = CartItem.objects.filter(cart=cart)
    else:
        items = []

    return render(request, 'cart/viewcart.html', {'items': items})

@login_required
@require_POST
def confirmorder(request):

    cart = Cart.objects.filter(user=request.user).first()

    if not cart:
        messages.error(request, "Your cart is empty!")
        return redirect('viewcart')

    items = CartItem.objects.filter(cart=cart)

    if not items.exists():
        messages.error(request, "Your cart is empty!")
        return redirect('viewcart')

    # Clear all products from the user's cart
    items.delete()

    messages.success(request, "Your order has been confirmed!")

    return render(request, 'cart/thankyou.html')

class AddCartAPIView(APIView):
    def get(self,request):
        cartobj=get_object_or_404(Cart,user=request.user)
        cartitems=CartItem.objects.filter(cart=cartobj)
        s_obj=CartItemSerializer(cartitems,many=True)
        return Response(s_obj.data,status=HTTP_200_OK)
    def post(self,request):
        s_obj=CartItemNormSer(data=request.data)
        uobj=request.user
        if s_obj.is_valid():
            cart_queryset=Cart.objects.filter(user=request.user)
            if len(cart_queryset)==0:
                cartobj=Cart.objects.create(user=uobj)
            cobj=cartobj if len(cart_queryset)==0 else cart_queryset[0]
            s_obj.validated_data['cart']=cobj
            s_obj.save()    
            return Response(status=HTTP_201_CREATED)
        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)
class ModifyCartAPIView(APIView):
    def put(self, request, pk):
        cartitem = get_object_or_404(CartItem, pk=pk)

        s_obj = CartItemNormSer(
            cartitem,
            data=request.data,
            partial=True
        )

        if s_obj.is_valid():
            s_obj.save()
            return Response(s_obj.data, status=HTTP_200_OK)

        return Response(s_obj.errors, status=HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        cartitem = get_object_or_404(CartItem, pk=pk)
        cartitem.delete()

        return Response(status=HTTP_200_OK)