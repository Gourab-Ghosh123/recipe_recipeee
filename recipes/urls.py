from django.urls import path
from . import views

urlpatterns = [
    path('', views.index , name='index'),
    path('pasta/' , views.pasta , name= 'pasta'),
    path('sandwich/' , views.sandwich , name= 'sandwich'),
    path('pizza/' , views.pizza , name= 'pizza'),
    path('frenchfries/' , views.frenchfries , name = 'frenchfries'),
    path('dosa/' , views.dosa , name= 'dosa'),
    path('cholebature/' , views.cholebhature , name= 'cholebhature'),
    path('biriyani/' , views.biriyani , name= 'biriyani'),
    path('gajarhalwa/' , views.gajarhalwa , name= 'gajarhalwa'),
    path('search/' , views.search_recipe , name = 'search_recipe'),
]