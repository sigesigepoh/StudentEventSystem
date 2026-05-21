from django.contrib import admin
from django.urls import path
from registrations import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/events/', views.event_handler, name='events_url'),
    path('api/registrations/', views.register_event, name='registrations_url'),
]