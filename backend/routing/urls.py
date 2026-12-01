from django.urls import path
from routing.views import automatic_routes

urlpatterns = [
    path("deliveries/<int:pk>/automatic-routes/", automatic_routes, name="automatic-routes"),
]
