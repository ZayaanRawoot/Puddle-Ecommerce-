from django.urls import path 
from . import views 

app_name= 'conversation'

urlpatterns = [
    path('', views.inbox, name='inbox'),
    path('<int:pk>/', views.detail, name='detail'),
    path('new/<int:item_pk>/', views.new_conversation, name='new'),#pass in the integer pk, to link to this we say conversation : new
    
]
