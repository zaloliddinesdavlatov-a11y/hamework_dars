from .views import contactListView,contactCreateApiView,contactUpdateApiView,contactDeleteApiView,contactRetrieveApiView,ContactMixedAPIView
from django.urls import path

urlpatterns = [
    path('contact/',contactListView.as_view(),name='contact_list'),
    path('contact/create/',contactCreateApiView.as_view(),name='contact_create'),
    path('contact/update/<int:pk>/',contactUpdateApiView.as_view(),name='contact_update'),
    path('contact/delete/<int:pk>/',contactDeleteApiView.as_view(),name='contact_update'),
    path('contact/detail/<int:pk>/',contactRetrieveApiView.as_view(),name='contact_update'),
    path('contact/mixed/<int:pk>/',ContactMixedAPIView.as_view(),name='Mixed_contact')
]
