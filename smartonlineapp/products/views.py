from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Products
from rest_framework.decorators import api_view
from .serializer import prdserializer
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK,HTTP_201_CREATED,HTTP_400_BAD_REQUEST
from rest_framework.pagination import PageNumberPagination


@login_required(login_url='loginurl')
def home(request):
    prds = Products.objects.all()
    return render(request, 'products/home.html', {'products': prds})


@login_required(login_url='loginurl')
def detailpage(request, pk):
    prd = Products.objects.get(prono=pk)
    return render(
        request,
        'products/detail.html',
        {'product': prd}
    )


@login_required(login_url='loginurl')
def addproduct(request):
    if request.method == 'POST':
        pass

    return render(request, 'products/addproduct.html')


@api_view(['GET','POST'])
def getproduct(request):
    if request.method=='GET':
        paginator=PageNumberPagination()
        paginator.page_size=3
        prds = Products.objects.all()
        pages=paginator.paginate_queryset(prds,request)
        s_obj = prdserializer(pages, many=True)
        return paginator.get_paginated_response(s_obj.data) 
    
    
    if request.method=='POST':
         s_obj = prdserializer(data=request.data)
         if s_obj.is_valid()==True:
             s_obj.save()
             return Response(status=HTTP_201_CREATED)
         else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)

@api_view(['GET','DELETE','PUT'])
def modifyproduct(request,pk):
    if request.method=='GET':
        prd=get_object_or_404(Products,pk=pk)
        s_obj=prdserializer(prd)
        return Response(s_obj.data,status=HTTP_200_OK)
    
    if request.method=='PUT':
        prd=get_object_or_404(Products,pk=pk)
        s_obj=prdserializer(prd,data=request.data,partial=True)
        if s_obj.is_valid()==True:
            s_obj.save()
            return Response(status=HTTP_200_OK)
        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)