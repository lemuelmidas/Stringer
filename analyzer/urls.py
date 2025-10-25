from django.urls import path
from .views import StringListCreateView, home

urlpatterns = [
    path('', home, name='home'),  # 👈 homepage
    path('strings/', StringListCreateView.as_view(), name='string-list-create'),
]
