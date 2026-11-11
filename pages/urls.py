from django.urls import path

from pages import editor_views, views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("projects/", views.projects, name="projects"),
    path("posts/", views.posts, name="posts"),
    path("posts/<slug:slug>/", views.post_detail, name="post"),
    path("donate/", views.donate, name="donate"),
    path("language/", views.set_language, name="set_language"),
    path("answer/", views.answer, name="answer"),
    path("editor/login/", editor_views.EditorLoginView.as_view(), name="editor_login"),
    path("editor/logout/", editor_views.EditorLogoutView.as_view(), name="editor_logout"),
    path("editor/", editor_views.editor_home, name="editor_home"),
    path("editor/posts/", editor_views.editor_posts, name="editor_posts"),
    path("editor/posts/new/", editor_views.editor_post, name="editor_post_new"),
    path("editor/posts/<int:pk>/", editor_views.editor_post, name="editor_post"),
    path("editor/posts/<int:pk>/unpublish/", editor_views.editor_post_unpublish, name="editor_post_unpublish"),
    path("editor/questions/", editor_views.editor_questions, name="editor_questions"),
    path("editor/questions/new/", editor_views.editor_question, name="editor_question_new"),
    path("editor/questions/<int:pk>/", editor_views.editor_question, name="editor_question"),
    path(
        "editor/questions/<int:pk>/unpublish/",
        editor_views.editor_question_unpublish,
        name="editor_question_unpublish",
    ),
    path("editor/questions/<int:pk>/answers/", editor_views.editor_answers, name="editor_answers"),
    path("editor/questions/<int:pk>/answers.csv", editor_views.editor_answers_csv, name="editor_answers_csv"),
    path("editor/giving/", editor_views.editor_giving, name="editor_giving"),
]
