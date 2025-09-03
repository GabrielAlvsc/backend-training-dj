from django.shortcuts import render

# Create your views here.

from rest_framework.decorators import api_view
from rest_framework.response import Response

def oi(x):
    return f'oi {x}'


@api_view(['GET'])
def api_overview(request):
    return Response({"message": oi("Gabriel")})