from django.urls import path
from todo.views import *

urlpatterns= [
    path('userhome',UserHomeView.as_view(),name='uhome'),
    path('addtodo',AddTodoView.as_view(),name='addtodo'),
    path('listtodo',TodoListView.as_view(),name='tlist'),
    path('deletetodo/<int:tid>',DeleteTodoView.as_view(),name='tododel'),    
    path("todo/edit/<int:tid>/", EditTodoView.as_view(), name="edittodo"),
    # path("statusupdate/<int:tid>",UpdateStatusView.as_view(),name="updatestatus"),
    # path("cancelupdate/<int:tid>",CancelStatusView.as_view(),name="cancelstatus"),
    path("statusupdate/<int:tid><str:status>",UpdatestatusView.as_view(),name="update")
]