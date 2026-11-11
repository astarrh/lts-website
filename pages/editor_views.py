import csv
from functools import wraps
from urllib.parse import urlencode

from django.contrib import messages
from django.contrib.auth.views import LoginView, LogoutView
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_http_methods

from pages.forms import GivingForm, PostForm, QuestionForm
from pages.models import Giving, Post, Question, allocate_slug


def editor_required(view):
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated:
            login = reverse("editor_login")
            query = urlencode({"next": request.get_full_path()})
            return redirect(f"{login}?{query}")
        if not request.user.is_staff:
            raise PermissionDenied
        return view(request, *args, **kwargs)

    return wrapped


class EditorLoginView(LoginView):
    template_name = "editor/login.html"
    redirect_authenticated_user = True

    def form_valid(self, form):
        user = form.get_user()
        if not user.is_staff:
            form.add_error(None, "This account cannot edit the site.")
            return self.form_invalid(form)
        return super().form_valid(form)


class EditorLogoutView(LogoutView):
    next_page = "home"


def load_giving():
    giving, _created = Giving.objects.get_or_create(pk=1)
    return giving


@editor_required
def editor_home(request):
    return render(
        request,
        "editor/home.html",
        {
            "page": "editor",
            "post_count": Post.objects.count(),
            "question_count": Question.objects.count(),
        },
    )


@editor_required
def editor_posts(request):
    return render(request, "editor/posts.html", {"page": "editor", "items": Post.objects.all()})


@editor_required
@require_http_methods(["GET", "POST"])
def editor_post(request, pk=None):
    post = get_object_or_404(Post, pk=pk) if pk else None
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            saved = form.save(commit=False)
            if form.cleaned_data.get("remove_image") and "image" not in request.FILES:
                if saved.image:
                    saved.image.delete(save=False)
                saved.image_alt_en = ""
                saved.image_alt_es = ""
            action = request.POST.get("action")
            gaps = saved.publication_gaps()
            if action == "publish":
                if gaps:
                    if saved.status == Post.PUBLISHED:
                        form.add_error(
                            None,
                            "This post is already published, so it still needs " + _and(gaps) + ".",
                        )
                    else:
                        saved.status = Post.DRAFT
                        saved.published_at = None
                        saved.save()
                        messages.error(
                            request,
                            "Draft saved. Still needed before publishing: " + _and(gaps) + ".",
                        )
                        return redirect("editor_post", pk=saved.pk)
                else:
                    if not saved.slug:
                        saved.slug = allocate_slug(saved.title_en, exclude_pk=saved.pk)
                    saved.status = Post.PUBLISHED
                    if not saved.published_at:
                        saved.published_at = timezone.now()
                    saved.save()
                    messages.success(request, "Published.")
                    return redirect("editor_post", pk=saved.pk)
            elif saved.status == Post.PUBLISHED:
                if gaps:
                    form.add_error(
                        None,
                        "This post is already published, so it still needs " + _and(gaps) + ".",
                    )
                else:
                    saved.save()
                    messages.success(request, "Saved.")
                    return redirect("editor_post", pk=saved.pk)
            elif action == "unpublish":
                form.add_error(None, "This post is already a draft.")
            else:
                saved.status = Post.DRAFT
                saved.published_at = None
                saved.save()
                messages.success(request, "Draft saved.")
                return redirect("editor_post", pk=saved.pk)
    else:
        form = PostForm(instance=post)
    return render(request, "editor/post.html", {"page": "editor", "form": form, "post": post})


@editor_required
@require_http_methods(["POST"])
def editor_post_unpublish(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.status = Post.DRAFT
    post.save(update_fields=["status", "updated_at"])
    messages.success(request, "Moved back to draft. It is off the public site.")
    return redirect("editor_post", pk=post.pk)


@editor_required
def editor_questions(request):
    return render(
        request,
        "editor/questions.html",
        {"page": "editor", "items": Question.objects.all(), "today": timezone.localdate()},
    )


@editor_required
@require_http_methods(["GET", "POST"])
def editor_question(request, pk=None):
    question = get_object_or_404(Question, pk=pk) if pk else None
    if request.method == "POST":
        form = QuestionForm(request.POST, instance=question)
        if form.is_valid():
            saved = form.save(commit=False)
            action = request.POST.get("action")
            gaps = saved.publication_gaps()
            if action == "publish":
                if gaps:
                    if saved.status == Question.PUBLISHED:
                        form.add_error(
                            None,
                            "This question is already scheduled, so it still needs " + _and(gaps) + ".",
                        )
                    else:
                        saved.status = Question.DRAFT
                        saved.published_at = None
                        saved.save()
                        messages.error(
                            request,
                            "Draft saved. Still needed before publishing: " + _and(gaps) + ".",
                        )
                        return redirect("editor_question", pk=saved.pk)
                else:
                    saved.status = Question.PUBLISHED
                    if not saved.published_at:
                        saved.published_at = timezone.now()
                    saved.save()
                    messages.success(request, "Scheduled. It will show on the days you set.")
                    return redirect("editor_question", pk=saved.pk)
            elif saved.status == Question.PUBLISHED:
                if gaps:
                    form.add_error(
                        None,
                        "This question is already scheduled, so it still needs " + _and(gaps) + ".",
                    )
                else:
                    saved.save()
                    messages.success(request, "Saved.")
                    return redirect("editor_question", pk=saved.pk)
            else:
                saved.status = Question.DRAFT
                saved.published_at = None
                saved.save()
                messages.success(request, "Draft saved.")
                return redirect("editor_question", pk=saved.pk)
    else:
        form = QuestionForm(instance=question)
    return render(
        request,
        "editor/question.html",
        {"page": "editor", "form": form, "question": question},
    )


@editor_required
@require_http_methods(["POST"])
def editor_question_unpublish(request, pk):
    question = get_object_or_404(Question, pk=pk)
    question.status = Question.DRAFT
    question.save(update_fields=["status", "updated_at"])
    messages.success(request, "Taken down. It no longer shows on the site.")
    return redirect("editor_question", pk=question.pk)


@editor_required
def editor_answers(request, pk):
    question = get_object_or_404(Question, pk=pk)
    answers = question.answers.all()
    return render(
        request,
        "editor/answers.html",
        {"page": "editor", "question": question, "answers": answers},
    )


@editor_required
def editor_answers_csv(request, pk):
    question = get_object_or_404(Question, pk=pk)
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="question-{question.pk}-answers.csv"'
    writer = csv.writer(response)
    writer.writerow(["answer", "submitted_at_pacific"])
    for answer in question.answers.all():
        submitted = timezone.localtime(answer.created_at)
        writer.writerow([answer.body, submitted.strftime("%Y-%m-%d %H:%M")])
    return response


@editor_required
@require_http_methods(["GET", "POST"])
def editor_giving(request):
    giving = load_giving()
    if request.method == "POST":
        form = GivingForm(request.POST, instance=giving)
        if form.is_valid():
            saved = form.save(commit=False)
            if request.POST.get("action") == "publish":
                gaps = saved.publication_gaps()
                if gaps:
                    saved.save()
                    messages.error(
                        request,
                        "Draft saved. The public page is unchanged. Still needed: " + _and(gaps) + ".",
                    )
                    return redirect("editor_giving")
                saved.publish_draft()
                saved.save()
                messages.success(request, "The how-to-give lines are updated on the donor page.")
                return redirect("editor_giving")
            saved.save()
            messages.success(request, "Draft saved. The public page is unchanged.")
            return redirect("editor_giving")
    else:
        form = GivingForm(instance=giving)
    return render(request, "editor/giving.html", {"page": "editor", "form": form, "giving": giving})


def _and(gaps):
    if len(gaps) == 1:
        return gaps[0]
    if len(gaps) == 2:
        return f"{gaps[0]} and {gaps[1]}"
    return ", ".join(gaps[:-1]) + ", and " + gaps[-1]
