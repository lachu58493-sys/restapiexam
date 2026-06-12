from PIL.ImageFile import ERRORS
from django.shortcuts import render
from requests import Response
from rest_framework.status import HTTP_404_NOT_FOUND
from rest_framework.views import APIView
from rest_framework import status,permissions
from app.models import Event

from app.serializers import EventSerailizer

# Create your views here.

class EventList(APIView):
    def get(self,request):
        s=Event.objects.all()
        event=EventSerailizer(s,many=True)
        return Response(event.data, status=status.HTTP_200_OK)

    def post(self,request):
        s=Event.objects.all(data=request.user)
        event = EventSerailizer(s, many=True)
        if(event.is_valid):
            event.save()
            return Response(event.data,status=status.HTTP_201_CREATED)
        return Response(ERRORS,status=status.HTTP_404_NOT_FOUND)

from app.serializers import EventSerailizer
class EventView(APIView):
    def get_object(self,pk):
        try:
            s = Event.objects.get(pk=pk)
        except:
            return EventSerializer
    def get(self,request,pk):

        s=Event.objects.get(pk=pk)
        if(s.is_valid):
            s.save()

    def put(self,request,pk):
        s = Event.objects.get(s,data=request.user)
        event = EventSerailizer(s)
        if (event.is_valid):
            event.save()
            return Response(event.data, status=status.HTTP_201_CREATED)

    def delete(self,request,pk):
        s=Event.objects.get(data=request.user)
        s.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)











