from django.urls import path
from .views import IncidentCreateView, IncidentDeleteView, IncidentDetailView, IncidentListView
app_name = "incidents"
urlpatterns = [
    path("", IncidentListView.as_view(), name="list"),
    path("new/", IncidentCreateView.as_view(), name="create"),
    path("<int:pk>/delete/", IncidentDeleteView.as_view(), name="delete"),
    path("<int:pk>/", IncidentDetailView.as_view(), name="detail"),
]
