from pages.copy import COPY, PEOPLE, POSTS, format_date


def _lang(request):
    lang = request.COOKIES.get("lang", "en")
    return lang if lang in COPY else "en"


def localized_posts(lang):
    posts = []
    for post in POSTS:
        paragraphs = post["paragraphs"][lang]
        posts.append(
            {
                "slug": post["slug"],
                "date": format_date(post["date"], lang),
                "title": post["title"][lang],
                "paragraphs": paragraphs,
                "excerpt": paragraphs[0],
            }
        )
    return posts


def site(request):
    lang = _lang(request)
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
    return {
        "lang": lang,
        "t": COPY[lang],
        "people": people,
        "posts": localized_posts(lang),
        "show_question": request.GET.get("question", "1") != "0",
        "answered": request.COOKIES.get("answered") == "1",
    }
