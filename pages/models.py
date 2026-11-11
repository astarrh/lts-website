from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class Post(models.Model):
    DRAFT = "draft"
    PUBLISHED = "published"
    STATUS_CHOICES = (
        (DRAFT, "Draft"),
        (PUBLISHED, "Published"),
    )

    title_en = models.CharField(max_length=200, blank=True)
    title_es = models.CharField(max_length=200, blank=True)
    body_en = models.TextField(blank=True)
    body_es = models.TextField(blank=True)
    image = models.ImageField(upload_to="posts/", blank=True)
    image_alt_en = models.CharField(max_length=200, blank=True)
    image_alt_es = models.CharField(max_length=200, blank=True)
    slug = models.SlugField(max_length=80, unique=True, null=True, blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default=DRAFT)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-published_at", "-id"]

    def __str__(self):
        return self.title_en or self.title_es or f"Post {self.pk}"

    def publication_gaps(self):
        gaps = []
        if not self.title_en.strip():
            gaps.append("an English title")
        if not self.title_es.strip():
            gaps.append("a Spanish title")
        if not self.body_en.strip():
            gaps.append("an English body")
        if not self.body_es.strip():
            gaps.append("a Spanish body")
        if self.image:
            if not self.image_alt_en.strip():
                gaps.append("an English description of the photo")
            if not self.image_alt_es.strip():
                gaps.append("a Spanish description of the photo")
        return gaps


class Question(models.Model):
    DRAFT = "draft"
    PUBLISHED = "published"
    STATUS_CHOICES = (
        (DRAFT, "Draft"),
        (PUBLISHED, "Published"),
    )

    prompt_en = models.TextField(blank=True)
    prompt_es = models.TextField(blank=True)
    starts_on = models.DateField(null=True, blank=True)
    ends_on = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default=DRAFT)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-starts_on", "-id"]

    def __str__(self):
        return (self.prompt_en or self.prompt_es or f"Question {self.pk}")[:80]

    def publication_gaps(self):
        gaps = []
        if not self.prompt_en.strip():
            gaps.append("an English prompt")
        if not self.prompt_es.strip():
            gaps.append("a Spanish prompt")
        if not self.starts_on:
            gaps.append("a start date")
        if not self.ends_on:
            gaps.append("an end date")
        return gaps

    def covers(self, day):
        return (
            self.status == self.PUBLISHED
            and self.starts_on is not None
            and self.ends_on is not None
            and self.starts_on <= day <= self.ends_on
        )


class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="answers")
    body = models.TextField()
    reader = models.CharField(max_length=80)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at", "id"]
        constraints = [
            models.UniqueConstraint(fields=["question", "reader"], name="one_answer_per_browser"),
        ]


class Giving(models.Model):
    address_en = models.TextField(blank=True)
    address_es = models.TextField(blank=True)
    check_note_en = models.TextField(blank=True)
    check_note_es = models.TextField(blank=True)
    payment_url = models.CharField(max_length=500, blank=True)
    payment_label_en = models.CharField(max_length=120, blank=True)
    payment_label_es = models.CharField(max_length=120, blank=True)
    draft_address_en = models.TextField(blank=True)
    draft_address_es = models.TextField(blank=True)
    draft_check_note_en = models.TextField(blank=True)
    draft_check_note_es = models.TextField(blank=True)
    draft_payment_url = models.CharField(max_length=500, blank=True)
    draft_payment_label_en = models.CharField(max_length=120, blank=True)
    draft_payment_label_es = models.CharField(max_length=120, blank=True)

    def publication_gaps(self):
        gaps = []
        if not self.draft_address_en.strip():
            gaps.append("an English address")
        if not self.draft_address_es.strip():
            gaps.append("a Spanish address")
        if not self.draft_check_note_en.strip():
            gaps.append("an English note about the check")
        if not self.draft_check_note_es.strip():
            gaps.append("a Spanish note about the check")
        if not self.draft_payment_url.strip():
            gaps.append("a payment link")
        if not self.draft_payment_label_en.strip():
            gaps.append("an English label for the link")
        if not self.draft_payment_label_es.strip():
            gaps.append("a Spanish label for the link")
        return gaps

    def publish_draft(self):
        self.address_en = self.draft_address_en.strip()
        self.address_es = self.draft_address_es.strip()
        self.check_note_en = self.draft_check_note_en.strip()
        self.check_note_es = self.draft_check_note_es.strip()
        self.payment_url = self.draft_payment_url.strip()
        self.payment_label_en = self.draft_payment_label_en.strip()
        self.payment_label_es = self.draft_payment_label_es.strip()


def allocate_slug(title, exclude_pk=None):
    base = (slugify(title) or "post")[:70]
    slug = base
    number = 2
    existing = Post.objects.all()
    if exclude_pk:
        existing = existing.exclude(pk=exclude_pk)
    while existing.filter(slug=slug).exists():
        suffix = f"-{number}"
        slug = f"{base[:80 - len(suffix)]}{suffix}"
        number += 1
    return slug


def question_on(day):
    return (
        Question.objects.filter(
            status=Question.PUBLISHED,
            starts_on__lte=day,
            ends_on__gte=day,
        )
        .order_by("-starts_on", "-id")
        .first()
    )


def today():
    return timezone.localdate()
