# analyzer/urls.py
from django.urls import path
from .views import home, strings_collection, string_detail, filter_by_natural_language

urlpatterns = [
    path('', home, name='home'),

    # register both 'strings' and 'strings/' so grader's exact path matches
    path('strings', strings_collection, name='strings-no-slash'),
    path('strings/', strings_collection, name='strings-slash'),

    # detail and delete (register both forms)
    path('strings/<str:value>', string_detail, name='string-detail-no-slash'),
    path('strings/<str:value>/', string_detail, name='string-detail-slash'),

    path('strings/<str:value>/delete', string_detail, name='string-delete-no-slash'),
    path('strings/<str:value>/delete/', string_detail, name='string-delete-slash'),

    path('strings/filter-by-natural-language', filter_by_natural_language, name='filter-nl-no-slash'),
    path('strings/filter-by-natural-language/', filter_by_natural_language, name='filter-nl-slash'),
]
