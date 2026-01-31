from idlelib.rpc import request_queue

from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from card.serializers import CartSerializer
from card.models import Cart, CartItem
from products.models import Product


class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)


class CartAddView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        product_id = request.data.get("product_id")
        quantity = request.data.get("quantity")

        if not product_id or not quantity:
            return Response(
                {"error": "product_id yoki quantity noto‘g‘ri"},
                status=400
            )

        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response(
                {"error": "Product topilmadi"},
                status=404
            )

        cart, _ = Cart.objects.get_or_create(user=request.user)

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product
        )

        if not created:
            item.quantity += int(quantity)
        else:
            item.quantity = int(quantity)

        item.save()

        return Response(
            {"detail": "Mahsulot savatga qo‘shildi"},
            status=200
        )

class CartRemoveView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        product_id = request.data.get("product_id")
        cart = Cart.objects.get(user=request.user)
        CartItem.objects.filter(cart=cart, product_id=product_id).delete()
        return Response({"detail": "Mahsulot savatdan ochirildi"})


class CartUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self,request):
        product_id=request.data.get("product_id")
        quantity=int(request.data.get("quantity"))

        cart=Cart.objects.get(user=request.user)
        item=CartItem.objects.get(cart=cart,product_id=product_id)
        item.quantity=quantity
        item.save()

        return Response({"detail": "Savat yangilandi"})

class CartClearView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        cart=Cart.objects.get(user=request.user)
        cart.item.all().delate()
        return Response({"detail": "Savat tozalandi"})





















