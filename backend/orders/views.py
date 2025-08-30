from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db import transaction
from .models import Order, OrderItem
from .serializers import OrderSerializer, CreateOrderSerializer
from products.models import Product

class OrderListView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by('-created_at')

class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_order(request):
    serializer = CreateOrderSerializer(data=request.data)
    if serializer.is_valid():
        try:
            with transaction.atomic():
                items_data = serializer.validated_data['items']
                shipping_address = serializer.validated_data['shipping_address']
                
                total_amount = 0
                order_items = []
                
                # Validate items and calculate total
                for item_data in items_data:
                    product_id = int(item_data['product_id'])
                    quantity = int(item_data['quantity'])
                    
                    try:
                        product = Product.objects.get(id=product_id, is_active=True)
                    except Product.DoesNotExist:
                        return Response(
                            {'error': f'Product with id {product_id} not found'}, 
                            status=status.HTTP_400_BAD_REQUEST
                        )
                    
                    if product.stock_quantity < quantity:
                        return Response(
                            {'error': f'Insufficient stock for {product.name}'}, 
                            status=status.HTTP_400_BAD_REQUEST
                        )
                    
                    item_total = product.price * quantity
                    total_amount += item_total
                    
                    order_items.append({
                        'product': product,
                        'quantity': quantity,
                        'price': product.price
                    })
                
                # Create order
                order = Order.objects.create(
                    user=request.user,
                    total_amount=total_amount,
                    shipping_address=shipping_address
                )
                
                # Create order items and update stock
                for item_data in order_items:
                    OrderItem.objects.create(
                        order=order,
                        product=item_data['product'],
                        quantity=item_data['quantity'],
                        price=item_data['price']
                    )
                    
                    # Update stock
                    product = item_data['product']
                    product.stock_quantity -= item_data['quantity']
                    product.save()
                
                order_serializer = OrderSerializer(order)
                return Response(order_serializer.data, status=status.HTTP_201_CREATED)
                
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)