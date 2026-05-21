from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import User, Event, Registration

@api_view(['GET', 'POST'])
def event_handler(request):
    if request.method == 'GET':
        events = Event.objects.all()
        data = [{"id": event.id, "title": event.title} for event in events]
        return Response(data, status=status.HTTP_200_OK)
        
    elif request.method == 'POST':
        title = request.data.get('title')
        if not title or len(title.strip()) == 0:
            return Response({"status": "error", "message": "Event title cannot be empty"}, status=status.HTTP_400_BAD_REQUEST)
        
        event = Event.objects.create(title=title)
        return Response({"status": "success", "message": f"Event '{event.title}' created successfully"}, status=status.HTTP_201_CREATED)

@api_view(['POST'])
def register_event(request):
    user_id = request.data.get('user_id')
    event_id = request.data.get('event_id')
    
    if not user_id or not event_id:
        return Response({
            "status": "error", 
            "message": "Both user_id and event_id must be provided"
        }, status=status.HTTP_400_BAD_REQUEST)
        
    try:
        user = User.objects.get(id=user_id)
        event = Event.objects.get(id=event_id)
        
        if Registration.objects.filter(user=user, event=event).exists():
            return Response({
                "status": "error",
                "message": "Student is already registered for this event"
            }, status=status.HTTP_400_BAD_REQUEST)
            
        Registration.objects.create(user=user, event=event)
        return Response({
            "status": "success", 
            "message": "Registered successfully"
        }, status=status.HTTP_201_CREATED)
        
    except (User.DoesNotExist, Event.DoesNotExist):
        return Response({
            "status": "error", 
            "message": "Invalid Data: User or Event does not exist"
        }, status=status.HTTP_404_NOT_FOUND)