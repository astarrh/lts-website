from urllib.parse import urlparse

from django import forms
from django.core.exceptions import ValidationError
from PIL import Image, UnidentifiedImageError

from pages.models import Giving, Post, Question

PHOTO_FORMATS = {"JPEG", "PNG", "WEBP"}
MAX_PHOTO_BYTES = 5 * 1024 * 1024


class PostForm(forms.ModelForm):
    remove_image = forms.BooleanField(required=False)

    class Meta:
        model = Post
        fields = [
            "title_en",
            "title_es",
            "body_en",
            "body_es",
            "image",
            "image_alt_en",
            "image_alt_es",
        ]
        widgets = {
            "title_en": forms.TextInput(),
            "title_es": forms.TextInput(),
            "body_en": forms.Textarea(),
            "body_es": forms.Textarea(),
            "image_alt_en": forms.TextInput(),
            "image_alt_es": forms.TextInput(),
        }

    def clean_image(self):
        image = self.cleaned_data.get("image")
        uploaded = getattr(image, "content_type", None)
        if not image or uploaded is None:
            return image
        if image.size > MAX_PHOTO_BYTES:
            raise ValidationError("Use a photo smaller than 5 MB.")
        try:
            opened = Image.open(image)
            opened.verify()
            image.seek(0)
            opened = Image.open(image)
            if opened.format not in PHOTO_FORMATS:
                raise ValidationError("Use a JPEG, PNG, or WebP photo.")
            image.seek(0)
        except ValidationError:
            raise
        except (UnidentifiedImageError, OSError):
            raise ValidationError("That file is not a photo we can use.")
        return image


class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ["prompt_en", "prompt_es", "starts_on", "ends_on"]
        widgets = {
            "prompt_en": forms.Textarea(),
            "prompt_es": forms.Textarea(),
            "starts_on": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
            "ends_on": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
        }

    def clean(self):
        cleaned = super().clean()
        start = cleaned.get("starts_on")
        end = cleaned.get("ends_on")
        if start and end and end < start:
            raise ValidationError("The end date has to fall on or after the start date. Nothing was saved.")
        if start and end:
            others = Question.objects.filter(status=Question.PUBLISHED).exclude(pk=self.instance.pk)
            clash = others.filter(starts_on__lte=end, ends_on__gte=start).first()
            if clash:
                raise ValidationError(
                    "Those dates overlap a question already scheduled "
                    f"from {clash.starts_on.isoformat()} to {clash.ends_on.isoformat()}. "
                    "Nothing was saved."
                )
        return cleaned


class GivingForm(forms.ModelForm):
    class Meta:
        model = Giving
        fields = [
            "draft_address_en",
            "draft_address_es",
            "draft_check_note_en",
            "draft_check_note_es",
            "draft_payment_url",
            "draft_payment_label_en",
            "draft_payment_label_es",
        ]
        widgets = {
            "draft_address_en": forms.Textarea(attrs={"rows": 4}),
            "draft_address_es": forms.Textarea(attrs={"rows": 4}),
            "draft_check_note_en": forms.Textarea(attrs={"rows": 3}),
            "draft_check_note_es": forms.Textarea(attrs={"rows": 3}),
            "draft_payment_url": forms.TextInput(),
            "draft_payment_label_en": forms.TextInput(),
            "draft_payment_label_es": forms.TextInput(),
        }

    def clean_draft_payment_url(self):
        url = (self.cleaned_data.get("draft_payment_url") or "").strip()
        if not url:
            return ""
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            raise ValidationError("The payment link has to start with https://.")
        return url
