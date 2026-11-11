from urllib.parse import urlparse

from django.utils import timezone

from pages.copy import format_date

READER_COOKIE = "reader"


def paragraphs(text):
    return [line.strip() for line in (text or "").replace("\r\n", "\n").split("\n") if line.strip()]


def safe_http_url(url):
    raw = (url or "").strip()
    parsed = urlparse(raw)
    if parsed.scheme in ("http", "https") and parsed.netloc:
        return raw
    return ""


def present_post(post, lang):
    spanish = lang == "es"
    body = post.body_es if spanish else post.body_en
    blocks = paragraphs(body)
    published = post.published_at
    return {
        "slug": post.slug,
        "date": format_date(timezone.localtime(published).date(), lang) if published else "",
        "title": post.title_es if spanish else post.title_en,
        "paragraphs": blocks,
        "excerpt": blocks[0] if blocks else "",
        "image": post.image.url if post.image else "",
        "image_alt": post.image_alt_es if spanish else post.image_alt_en,
    }


def present_giving(giving, lang):
    spanish = lang == "es"
    address = giving.address_es if spanish else giving.address_en
    note = giving.check_note_es if spanish else giving.check_note_en
    label = giving.payment_label_es if spanish else giving.payment_label_en
    return {
        "address": paragraphs(address),
        "check_note": note.strip(),
        "payment_url": safe_http_url(giving.payment_url),
        "payment_label": label.strip(),
    }
