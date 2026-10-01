from django.http import HttpResponseRedirect
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from pages.copy import ADDRESS, PAYPAL_URL
from pages.context_processors import localized_posts, _lang


def home(request):
    return render(
        request,
        "home.html",
        {"page": "home", "error": request.GET.get("error") == "1"},
    )


def about(request):
    return render(request, "about.html", {"page": "about"})


def projects(request):
    return render(request, "projects.html", {"page": "projects"})


def posts(request):
    return render(request, "posts.html", {"page": "posts"})


def post_detail(request, slug):
    lang = _lang(request)
    match = next((item for item in localized_posts(lang) if item["slug"] == slug), None)
    if match is None:
        return render(request, "missing.html", {"page": "posts"}, status=404)
    return render(request, "post.html", {"page": "posts", "post": match})


def donate(request):
    return render(
        request,
        "donate.html",
        {"page": "donate", "address": ADDRESS, "paypal_url": PAYPAL_URL},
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
    if not text:
        return redirect("/?error=1")
    response = redirect("home")
    response.set_cookie("answered", "1", max_age=60 * 60 * 24 * 365, samesite="Lax")
    return response
