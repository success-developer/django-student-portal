from django.forms import modelform
from .models import customer

class customerform(modelform):
    class meta:
        model = customer
        fields ='__all__'