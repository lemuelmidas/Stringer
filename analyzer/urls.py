from django.urls import path
from .views import home, StringListCreateView, string_detail_view, delete_string_view

urlpatterns = [
    path('', home, name='home'),
    path('strings/', StringListCreateView.as_view(), name='string-list-create'),
    path('strings/<str:text_value>/', string_detail_view, name='string-detail'),
    path('strings/<str:text_value>/delete/', delete_string_view, name='string-delete'),
]
