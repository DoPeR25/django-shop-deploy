from django.shortcuts import render # Убедитесь, что эта строка есть в самом верху!
from rest_framework import generics
from .models import Product
from .serializers import ProductSerializer

class ProductListAPI(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class ProductDetailAPI(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

# --- ДОБАВЬТЕ ЭТОТ КОД В КОНЕЦ ФАЙЛА ---
def index_view(request):
    return render(request, 'index.html')