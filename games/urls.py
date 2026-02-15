from django.urls import path
from . import views

app_name = "games"

urlpatterns = [
    path("", views.game_list, name="game_list"),
    path("create/", views.create_game, name="create_game"),
    path("<str:room_name>/", views.game_view, name="game_view"),
    path("<str:room_name>/delete/", views.delete_game, name="delete_game"),  # ✅ ahora existe
]
