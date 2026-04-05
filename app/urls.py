from django.urls import path
from .views import RoleListCreateView, UserListCreateView

urlpatterns = [
    path('roles/', RoleListCreateView.as_view(), name='roles-list-create'),
    path('users/', UserListCreateView.as_view(), name='users-list-create'),
]