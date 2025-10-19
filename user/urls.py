from django.urls import path
from .views import index, showUsers, question_list, question_detail

urlpatterns = [

    path("", index, name="index"),
    path("colors/", showUsers, name="colors"),
    path("questions/", question_list, name="questions"),
    path("questions/<int:pk>", question_detail, name="question_detail")
]   