import json
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async
from .models import Game

class GameConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope['url_route']['kwargs']['room_id'] #Saca el nombre de la sala desde la URL
        self.room_group_name = f'game_{self.room_id}'

        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data): # click en el tablero
        data = json.loads(text_data)
        index = int(data['square'])
        user = self.scope['user']

        # Busca la partida desde la BD
        game = await sync_to_async(Game.objects.get)(room_name=self.room_id)
        board = game.get_board()

        # Obtiene los usuarios
        owner = await sync_to_async(lambda: game.owner)()
        player2 = await sync_to_async(lambda: game.player2)()

        # Validar turno
        if game.state != "active":
            return
        if game.active_player == 1 and user != owner:
            return
        if game.active_player == 2 and user != player2:
            return
        if board[index] != "":
            return

        # Marcar ficha
        board[index] = "X" if game.active_player == 1 else "O"
        game.set_board(board)
        game.active_player = 2 if game.active_player == 1 else 1 # cambia turno

        # Revisar ganador
        winner = self.check_winner(board)
        if winner:
            game.state = "won"
            game.winner = winner
        elif "" not in board: # no casillas vacias
            game.state = "tie"

        await sync_to_async(game.save)()

        # Enviar actualización a todos
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'send_game',
                'data': {
                    'board': board,
                    'state': game.state,
                    'winner': game.winner
                }
            }
        )

    async def send_game(self, event):
        await self.send(text_data=json.dumps(event['data']))

    def check_winner(self, b):
        wins = [
            (0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)
        ]
        for a,b1,c in wins:
            if b[a] != "" and b[a] == b[b1] == b[c]:
                return 1 if b[a] == "X" else 2
        return None
