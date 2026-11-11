import secrets

from django.db import IntegrityError
from django.http import HttpResponseRedirect
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from pages.models import Answer, Post, question_on, today
from pages.context_processors import _lang
from pages.editor_views import load_giving
from pages.present import READER_COOKIE, present_giving, present_post

READER_MAX_AGE = 60 * 60 * 24 * 365


def home(request):
    response = render(request, "home.html", {"page": "home", "error": request.GET.get("error") == "1"})
    if not request.COOKIES.get(READER_COOKIE):
        _set_reader(response, request, secrets.token_urlsafe(24))
    return response


def about(request):
    return render(request, "about.html", {"page": "about"})


def projects(request):
    return render(request, "projects.html", {"page": "projects"})


def posts(request):
    return render(request, "posts.html", {"page": "posts"})


def post_detail(request, slug):
    lang = _lang(request)
    post = Post.objects.filter(status=Post.PUBLISHED, slug=slug).first()
    if post is None:
        return render(request, "missing.html", {"page": "posts"}, status=404)
    return render(request, "post.html", {"page": "posts", "post": present_post(post, lang)})


def donate(request):
    lang = _lang(request)
    return render(
        request,
        "donate.html",
        {"page": "donate", "giving": present_giving(load_giving(), lang)},
    )


def set_language(request):
    lang = request.GET.get("lang", "en")
    if lang not in ("en", "es"):
        lang = "en"
    next_url = request.GET.get("next") or "/"
    if not url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        next_url = "/"
    response = HttpResponseRedirect(next_url)
    response.set_cookie("lang", lang, max_age=60 * 60 * 24 * 365, samesite="Lax")
    return response


@require_POST
def answer(request):
    text = (request.POST.get("answer") or "").strip()
    question = question_on(today())
    posted_id = (request.POST.get("question") or "").strip()
    if question is None or str(question.pk) != posted_id:
        return redirect("home")
    if not text or len(text) > 4000:
        return redirect("/?error=1")
    token = _reader(request)
    if not Answer.objects.filter(question=question, reader=token).exists():
        try:
            Answer.objects.create(question=question, body=text, reader=token)
        except IntegrityError:
            pass
    response = redirect("home")
    _set_reader(response, request, token)
    return response


def _reader(request):
    token = request.COOKIES.get(READER_COOKIE, "")
    if 20 <= len(token) <= 80 and token.isascii() and " " not in token:
        return token
    return secrets.token_urlsafe(24)


def _set_reader(response, request, token):
    if request.COOKIES.get(READER_COOKIE) == token:
        return
    response.set_cookie(
        READER_COOKIE,
        token,
        max_age=READER_MAX_AGE,
        httponly=True,
        samesite="Lax",
        secure=request.is_secure(),
    )
