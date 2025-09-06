from django.urls import path
from . import views

urlpatterns = [
    path('calculations/', views.CalculationListView.as_view(), name='calculation-list'),
    path('calculations/create/', views.CalculationCreateView.as_view(), name='calculation-create'),
    path('calculations/<int:pk>/', views.CalculationRetrieveUpdateDestroyView.as_view(), name='calculation-detail'),
]