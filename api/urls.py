from django.urls import path

# Importar funciones views
from .views import (
    get_server_status,
    get_errors,
    create_error,
    update_error,
    delete_error
)

urlpatterns = [
    path('status/', get_server_status),
    path('errors/', get_errors),
    path('errors/create/', create_error),
    path('errors/update/<int:id>/', update_error),
    path('errors/delete/<int:id>/', delete_error),
]
