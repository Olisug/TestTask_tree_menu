from django.urls import path
from .views import index, LevelListView

app_name = 'TreeMenu'

urlpatterns = [
    path('', LevelListView.as_view(), name='level-list'),
    path('<str:slug>/', index, name='index'),
]
