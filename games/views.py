from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Game

@login_required(login_url="/users/login/")
def game_list(request):
    games = Game.objects.all()
    return render(request, "games/game_list.html", {"games": games})

@login_required(login_url="/users/login/")
def create_game(request):
    error = None
    if request.method == "POST":
        room_name = request.POST.get("room_name")
        if Game.objects.filter(room_name=room_name).exists():
            error = "Ya existe una sala con ese nombre."
        else:
            game = Game.objects.create(
                room_name=room_name,
                owner=request.user,
            )
            return redirect("games:game_view", room_name=room_name)
    return render(request, "games/create_game.html", {"error": error})

@login_required(login_url="/users/login/")
def game_view(request, room_name):
    game = get_object_or_404(Game, room_name=room_name)

    if game.player2 is None and request.user != game.owner:  # Asigna jugador 2 si está vacío
        game.player2 = request.user
        game.save()

    board = game.get_board()
    board_rows = [board[i:i+3] for i in range(0, 9, 3)]

    return render(request, "games/game_view.html", {
        "game": game,
        "room_id": game.room_name,
        "board_rows": board_rows,
    })

@login_required(login_url="/users/login/")
def delete_game(request, room_name):
    game = get_object_or_404(Game, room_name=room_name)
    if request.user == game.owner:
        game.delete()
    return redirect("games:game_list")
