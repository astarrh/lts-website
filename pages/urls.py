from django.urls import path

from pages import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("projects/", views.projects, name="projects"),
    path("posts/", views.posts, name="posts"),
    path("posts/<slug:slug>/", views.post_detail, name="post"),
    path("donate/", views.donate, name="donate"),
    path("language/", views.set_language, name="set_language"),
    path("answer/", views.answer, name="answer"),
]
