# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status

# from .models import Book
# from .serializers import BookSerializer

# class BookListCreateView(APIView):
#     def get(self,request):
#         books = Book.objects.all()
#         serializer = BookSerializer(books , many = True)
        
#         return Response(serializer.data)
    
#     def post(self,request):
#         serializer = BookSerializer(data=request.data)
        
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data , status=status.HTTP_201_CREATED)
        
#         return Response(serializer.errors , status= status.HTTP_400_BAD_REQUEST)


from rest_framework import viewsets
from .models import Book
from .serializers import BookSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsOwnerOrReadOnly

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated , IsOwnerOrReadOnly]
    
    filter_backends = [DjangoFilterBackend , SearchFilter]
    filterset_fields = ['author']
    search_fields = ['title', 'author']
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
        
        
        
    
