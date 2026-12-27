from rest_framework.serializers import ModelSerializer
from rest_framework.exceptions import ValidationError
from .models import Products

class prdserializer(ModelSerializer):
    class Meta:
        model = Products
        fields = '__all__'
        
    def validate(self,validate_data):
        price=validate_data['price']
        if price<=0:
            raise ValidationError('negative price is not allowed')
        return validate_data