from django.urls import path

from . import views

urlpatterns = [
    path("", views.SprintListCreateView.as_view(), name="sprint-list"),
    path("<int:pk>/", views.SprintDetailView.as_view(), name="sprint-detail"),
    path("<int:pk>/close/", views.CloseSprintView.as_view(), name="sprint-close"),
]
