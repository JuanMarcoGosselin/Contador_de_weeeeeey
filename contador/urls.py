from django.urls import path
from .views import home, Leaderboard

urlpatterns = [
    path('home/', home, name='home'),
    path('Leaderboard/', Leaderboard, name='Leaderboard'),
]
