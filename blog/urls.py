from . import views
from django.urls import path

urlpatterns = [
    path('', views.Home.as_view(), name='home'),
    path('search', views.search_feature, name='search-view'),
    path('resources', views.Resources.as_view(), name='resources'),
    path('advocate', views.Advocacy.as_view(), name='advocate'),
    path('submit', views.Submit.as_view(), name='submit-resources'),
    path('submit/success', views.SubmitSuccess.as_view(), name='submit-success'),
    path('about', views.About.as_view(), name='about'),
    path('<str:state>', views.state, name='state'),
]
