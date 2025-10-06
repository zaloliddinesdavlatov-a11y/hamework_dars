
from django.shortcuts import render
from .serializers import ContactSerializer
from .models import Contact
from rest_framework.generics import ListAPIView,CreateAPIView,UpdateAPIView,RetrieveAPIView,DestroyAPIView,RetrieveUpdateDestroyAPIView

class contactListView(ListAPIView):
    """it is beautifull"""
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer


class contactCreateApiView(CreateAPIView):
    """it is beautifull"""
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class contactUpdateApiView(UpdateAPIView):
    """it is beautifull"""
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class contactDeleteApiView(DestroyAPIView):
    """it is beautifull"""
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class contactRetrieveApiView(RetrieveAPIView):
    """it is beautifull"""
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer


class ContactMixedAPIView(RetrieveUpdateDestroyAPIView):
    """it is beautifull"""
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer






