from django.urls import path
from .views import home, StringListCreateView, string_detail_view, delete_analyzed_string

urlpatterns = [
    path('', home, name='home'),
    path('strings/', StringListCreateView.as_view(), name='string-list-create'),
    path('strings/<str:value>/', string_detail_view, name='string-detail'),
    path('strings/<str:value>/delete/', delete_analyzed_string, name='string-delete'),
]
