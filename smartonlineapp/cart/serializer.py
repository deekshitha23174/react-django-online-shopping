
from products.models import Products
from rest_framework import serializers
from .models import Cart, CartItem


class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = '__all__'


class CartItemNormSer(serializers.Serializer):
    Prdno = serializers.IntegerField()
    Quantity = serializers.IntegerField()
    sgst = serializers.IntegerField()
    cgst = serializers.IntegerField()
    def create(self, validated_data):
        pno = validated_data['Prdno']
        qty = validated_data['Quantity']
        sgst = validated_data['sgst']
        cgst = validated_data['cgst']
        cartobj = validated_data['cart']
        Prdobj = Products.objects.get(prono=pno)
        amt = (
            Prdobj.price
            + Prdobj.price * (sgst / 100)
            + Prdobj.price * (cgst / 100)
        )
        Cartitemsobj = CartItem.objects.create(
            cart=cartobj,
            product=Prdobj,
            quantity=qty,
            amount=round(amt * qty)
        )
        return Cartitemsobj
