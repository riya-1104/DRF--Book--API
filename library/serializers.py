from rest_framework import serializers
from .models import Book
from datetime import date

class BookSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Book
        fields = '__all__'
        read_only_fields = ['owner']
        
    def validate_published_year(self , value):
        current_year = date.today().year
        
        if value > current_year:
            raise serializers.ValidationError("Published year cannot be in the future")
        
        return value
        
        
