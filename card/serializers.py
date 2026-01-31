from rest_framework import serializers
from card.models import Cart,CartItem
from products.serializers import ProductsSerializer

class CartItemSerializer(serializers.ModelSerializer):
    product=ProductsSerializer(read_only=True)

    class Meta:
        model=CartItem
        fields=("id", "product", "quantity")


class CartSerializer(serializers.ModelSerializer):
    items=CartItemSerializer(many=True)

    class Meta:
        model=Cart
        fields=("id","items")