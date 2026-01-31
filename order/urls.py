from django.urls import path
from .views import *

urlpatterns=[
    path('create/', OrderCreatedView.as_view()),
    path('list/', OrderListView.as_view()),
    path('detail/<int:pk>', OrderDatailView.as_view()),
    path('status/<int:pk>', OrderStatusUpdateView.as_view()),
    path('cancel/<int:pk>', OrderCancelView.as_view()),
]