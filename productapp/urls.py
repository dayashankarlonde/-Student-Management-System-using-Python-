from django.urls import path, include
from .import views                   #we used .import coz we import file from same app.
from django.conf import settings
from django.conf.urls.static import static


# //name='showproduct'
urlpatterns = [
   path("MyFirstFunction/",views.My_First_Function),
   path("GivemeaddProduct/",views.Give_me_Product),
   path("GivemeshowProduct/",views.Give_me_Show_Product,name='showproduct'),
   path("Givemeupdateproduct/",views. Give_me_update_product),
   path("Givemedeleteproduct/",views.Give_me_delete_product),
   path("showproductupdate/",views.Show_Product_Update),
   path("showproductdelete/",views.Show_Product_Delete),



   path("Addproduct/",views.Add_Product),
   path("showproduct/",views.Show_Product),
   path("updateproduct/",views.Update_Product),
   path("deleteproduct/",views.delete_Product),
































   


               #django rest API.
   path("AddproductAPI/", views.Add_product_API),
   path("UpdateproductAPI/<pid>",views.update_product_API),
   path("DeleteproductAPI/<pid>",views.update_product_API),
   path("ShowallproductAPI/",views.View_all_Product_API),


                    


                  #serializer
   path("UpdateproductAPI1/<pid>",views.update_product_API1)
   


]


  
#1285@thekiranacademy.com




#we face page error when url not match.