from django.db import migrations

ADDRESS = "Listen To Shafter, Inc.\n553 Padre Ave.\nShafter, CA 93263"
PAYPAL_URL = "https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&hosted_button_id=S6PXTEXMBEW3S&source=url"


def seed(apps, schema_editor):
    Giving = apps.get_model("pages", "Giving")
    Giving.objects.update_or_create(
        pk=1,
        defaults={
            "address_en": ADDRESS,
            "address_es": ADDRESS,
            "check_note_en": "Make the check payable to Listen To Shafter, Inc.",
            "check_note_es": "Haga el cheque a nombre de Listen To Shafter, Inc.",
            "payment_url": PAYPAL_URL,
            "payment_label_en": "Give through PayPal",
            "payment_label_es": "Donar por PayPal",
            "draft_address_en": ADDRESS,
            "draft_address_es": ADDRESS,
            "draft_check_note_en": "Make the check payable to Listen To Shafter, Inc.",
            "draft_check_note_es": "Haga el cheque a nombre de Listen To Shafter, Inc.",
            "draft_payment_url": PAYPAL_URL,
            "draft_payment_label_en": "Give through PayPal",
            "draft_payment_label_es": "Donar por PayPal",
        },
    )


class Migration(migrations.Migration):
    dependencies = [
        ("pages", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed, migrations.RunPython.noop),
    ]
