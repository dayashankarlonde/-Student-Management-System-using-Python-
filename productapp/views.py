from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Productlist

from rest_framework.decorators import api_view    #import decorator
from rest_framework.response import Response      #import response


from .serilizers import productserializer



def Add_Product(request):
    if request.method == "POST":
        pid = request.POST.get("pid")
        pname = request.POST.get("pname")
        price = request.POST.get("price")
        pimg = request.FILES.get("pimg")   # IMPORTANT

        pdb = Productlist.objects.create(
            pid=pid,
            pname=pname,
            price=price,
            pimg=pimg
        )
        pdb.save()

        return render(request, 'Addproduct.html', {"msg": "Product Added Successfully!"})

    return render(request, 'Addproduct.html')

def Show_Product(request):
    pdb = None
    msg = ""

    if request.method == "GET":
        pid = request.GET.get("pid")  # get the PID from form
        if pid:
            pdb = Productlist.objects.filter(pk=pid).first()  # safe way
            if not pdb:
                msg = "Product not found!"

    return render(request, "showproduct.html", {"pdb": pdb, "msg": msg})



def Update_Product(request):
    if request.method =="GET":
        pid=request.GET.get("pid")
        pdb=Productlist.objects.filter(pid=pid)
        pdb.update(
            pname=request.GET.get("pname"),
            price=request.GET.get("price"),
            pimg=request.GET.get("pimg")
        )
        return render(request,'updateproduct.html',{'pdb':pdb})



def Show_Product_Update(request):
    if request.method == 'GET':
      pid=request.GET.get("pid")
      pdb=Productlist.objects.get(pid=pid)
      return render(request,'updateproduct.html',{'pdb':pdb})


def delete_Product(request):
    if request.method =="GET":
        pid=request.GET.get("pid")
        pdb=Productlist.objects.filter(pid=pid).delete()
        return render(request,'Deleteproduct.html',{"msg":"Product delete successsfully." }) #render allow one dictinary
    

def Show_Product_Delete(request):
    if request.method == 'GET':
      pid=request.GET.get("pid")
      pdb=Productlist.objects.get(pid=pid)
      return render(request,'Deleteproduct.html',{'pdb':pdb})
   












































# Create your views here.
def My_First_Function(request):
    return HttpResponse("My First App")


def Give_me_Product(request):
    return render(request,'Addproduct.html')

def Give_me_Show_Product(request):
    return render(request,'showproduct.html')

def Give_me_update_product(request):
    return render(request,'updateproduct.html')

def Give_me_delete_product(request):
    return render(request,'Deleteproduct.html')

# def Add_Product(request):
#     pid = request.GET['pid']
#     pname = request.GET["pname"]
#     price = request.GET["price"]
#     pimg= request.GET['pimg']
                      # for django rest API


@api_view(['POST'])    # for add data .
def Add_product_API(request):
    userbrowser= request.data
    Productlist.objects.create(
        pid=userbrowser["pid"],
        pname=userbrowser["pname"],
        price=userbrowser["price"],
        pimg=userbrowser["pimg"]
    )
    response=Response(userbrowser)
    return response


# for update
@api_view(['PUT'])
def update_product_API(request, pid):
    userbrowser= request.data
    pdb=Productlist.objects.get(pid= pid)
    pdb.pname=userbrowser['pname']
    pdb.price=userbrowser['price']
    pdb.pimg=userbrowser['pimg']
    pdb.save()
    response=Response(userbrowser)
    return response
    

#for delete.
@api_view(['DELETE'])     #api_view is function
def Delete_product_API(request, pid):
    Productlist.objects.filter(pid = pid).delete()
    return Response("Product Delete Succuessfully.......")

# for view all product
@api_view(['GET'])
def View_all_Product_API(request):
    pdb=Productlist.objects.all().values()
    pdblist=list(pdb)
    response= Response(pdblist)
    return response




#serilizers
@api_view(['PUT'])           #create another function for serializer its just for concept
def update_product_API1(request, pid):
    userbrowser= request.data
    pdb=Productlist.objects.get(pid= pid)
    pdb.pname=userbrowser['pname']
    pdb.price=userbrowser['price']
    pdb.pimg=userbrowser['pimg']
    pdb.save()
    user= productserializer(userbrowser)
    response=Response(user)
    return response