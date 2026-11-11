from pages.copy import COPY, PEOPLE, PROGRAMS
from pages.models import Answer, Post, question_on, today
from pages.present import READER_COOKIE, present_post


def _lang(request):
    lang = request.COOKIES.get("lang", "en")
    return lang if lang in COPY else "en"


def _answered(request, question):
    if question is None:
        return False
    token = request.COOKIES.get(READER_COOKIE, "")
    if not token:
        return False
    return Answer.objects.filter(question=question, reader=token).exists()


def site(request):
    lang = _lang(request)
    question = question_on(today())
    people = [
        {
            "name": person["name"],
            "role": person["role"][lang],
            "image": person["image"],
            "alt": person["alt"][lang],
            "flip": person["flip"],
            "paragraphs": person["paragraphs"][lang],
        }
        for person in PEOPLE
    ]
    programs = [
        {
            "name": program["name"][lang],
            "paragraphs": program["paragraphs"][lang],
            "link": program.get("link", ""),
            "link_label": program.get("link_label", {}).get(lang, ""),
        }
        for program in PROGRAMS
    ]
    posts = [
        present_post(post, lang)
        for post in Post.objects.filter(status=Post.PUBLISHED).order_by("-published_at", "-id")
    ]
    prompt = ""
    question_id = None
    if question is not None:
        prompt = question.prompt_es if lang == "es" else question.prompt_en
        question_id = question.pk
    return {
        "lang": lang,
        "t": COPY[lang],
        "people": people,
        "programs": programs,
        "posts": posts,
        "show_question": question is not None,
        "question_prompt": prompt,
        "question_id": question_id,
        "answered": _answered(request, question),
    }
