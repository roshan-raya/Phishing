from django.urls import path
from . import views

app_name = 'campaigns'

urlpatterns = [
    path('', views.index, name='index'),
    path('campaigns/', views.campaign_list, name='campaign_list'),
    path('campaigns/<int:campaign_id>/', views.campaign_detail, name='campaign_detail'),
    path('campaigns/create/', views.create_campaign, name='create_campaign'),
]
