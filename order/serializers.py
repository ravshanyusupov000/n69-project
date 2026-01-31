from rest_framework import serializers

from order.models import Order, OrderItem
from products.serializers import ProductsSerializer

class OrderItemSerializer(serializers.ModelSerializer):
    product=ProductsSerializer(read_only=True)

    class Meta:
        model=OrderItem
        fields="__all__"


class OrderSerializer(serializers.ModelSerializer):
    items=OrderItemSerializer(many=True)

    class Meta:
        model=Order
        fields="__all__"