from django.db import models
from django.contrib.auth.models import User
import json

class Game(models.Model):
    room_name = models.CharField(max_length=50, unique=True)
    owner = models.ForeignKey(User, related_name="owner", on_delete=models.CASCADE)
    player2 = models.ForeignKey(User, related_name="player2", null=True, blank=True, on_delete=models.CASCADE)

    board = models.TextField(default=json.dumps([""] * 9))  
    active_player = models.IntegerField(default=1)
    state = models.CharField(max_length=20, default="active")  
    winner = models.IntegerField(null=True, blank=True)

    def get_board(self):
        return json.loads(self.board) # coge el texto JSON de la tabla y lo convierte en una lista de Python para usar el tablero.

    def set_board(self, board):
        self.board = json.dumps(board)

    def delete_game(self):
        self.delete()  
