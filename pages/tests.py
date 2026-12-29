from datetime import timedelta
from io import BytesIO

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client, TestCase
from django.utils import timezone
from PIL import Image

from pages.models import Answer, Giving, Post, Question


def png_upload(name="note.png"):
    buffer = BytesIO()
    Image.new("RGB", (8, 8), (28, 35, 49)).save(buffer, format="PNG")
    return SimpleUploadedFile(name, buffer.getvalue(), content_type="image/png")


def schedule(prompt, start, end, status=Question.PUBLISHED):
    return Question.objects.create(
        prompt_en=prompt,
        prompt_es=f"ES {prompt}",
        starts_on=start,
        ends_on=end,
        status=status,
        published_at=timezone.now() if status == Question.PUBLISHED else None,
    )


class PublicSiteTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.today = timezone.localdate()

    def test_home_opens_on_the_work_when_no_question_covers_today(self):
        response = self.client.get("/")
        self.assertNotContains(response, "Current Question")
        self.assertContains(response, "civic participation is necessary")
        self.assertContains(response, ">Donate<")
        self.assertContains(response, 'alt="Listen to Shafter"', count=3)
        self.assertContains(response, "/static/img/logo.svg", count=3)
        self.assertContains(response, 'class="home-logo"')
        html = response.content.decode()
        self.assertLess(html.find('class="home-logo"'), html.find("<h1>Our Organization</h1>"))
        self.assertNotContains(response, "check back")

    def test_scheduled_question_takes_the_first_screen(self):
        schedule("What should neighbors know?", self.today, self.today)
        response = self.client.get("/")
        self.assertContains(response, "Current Question")
        self.assertContains(response, "What should neighbors know?")
        self.assertContains(response, "<textarea")
        self.assertContains(response, ">Donate<")
        self.assertNotContains(response, 'class="home-logo"')

    def test_a_question_outside_today_stays_off_the_home_page(self):
        schedule("An old question", self.today - timedelta(days=10), self.today - timedelta(days=2))
        response = self.client.get("/")
        self.assertNotContains(response, "An old question")
        self.assertNotContains(response, "Current Question")

    def test_spanish_switches_the_whole_page(self):
        schedule("What should neighbors know?", self.today, self.today)
        self.client.cookies["lang"] = "es"
        response = self.client.get("/")
        self.assertContains(response, "Pregunta actual")
        self.assertContains(response, "ES What should neighbors know?")
        self.assertContains(response, ">Donar<")
        self.assertContains(response, '<html lang="es">')

    def test_one_answer_is_kept_for_this_browser(self):
        question = schedule("What should neighbors know?", self.today, self.today)
        response = self.client.post("/answer/", {"answer": "The evening market.", "question": question.pk})
        self.assertRedirects(response, "/")
        self.assertEqual(Answer.objects.count(), 1)
        home = self.client.get("/")
        self.assertContains(home, "Thank you")
        self.assertNotContains(home, "The evening market.")
        self.assertNotContains(home, "<textarea")
        again = self.client.post("/answer/", {"answer": "A second try.", "question": question.pk})
        self.assertRedirects(again, "/")
        self.assertEqual(Answer.objects.count(), 1)
        self.assertEqual(Answer.objects.get().body, "The evening market.")

    def test_a_later_question_can_be_answered_on_the_same_browser(self):
        first = schedule("First", self.today, self.today)
        self.client.post("/answer/", {"answer": "One.", "question": first.pk})
        first.status = Question.DRAFT
        first.save()
        second = schedule("Second", self.today, self.today)
        self.client.post("/answer/", {"answer": "Two.", "question": second.pk})
        self.assertEqual(Answer.objects.count(), 2)
        home = self.client.get("/")
        self.assertContains(home, "Second")
        self.assertContains(home, "Thank you")

    def test_blank_answer_stays_on_the_question(self):
        question = schedule("What should neighbors know?", self.today, self.today)
        response = self.client.post("/answer/", {"answer": "   ", "question": question.pk})
        self.assertRedirects(response, "/?error=1")
        home = self.client.get("/?error=1")
        self.assertContains(home, "Enter your answer")
        self.assertContains(home, "<textarea")
        self.assertEqual(Answer.objects.count(), 0)

    def test_about_keeps_the_sequence(self):
        response = self.client.get("/about/")
        html = response.content.decode()
        self.assertLess(html.find("about_header.jpg"), html.find("bio_katie.jpg"))
        self.assertLess(html.find("bio_katie.jpg"), html.find("bio_melissa.jpg"))
        self.assertLess(html.find("bio_melissa.jpg"), html.find("bio_adam.jpg"))
        self.assertNotContains(response, "Wheatley")
        self.assertContains(response, "Citizen of the Year")

    def test_projects_page_names_the_four_programs(self):
        response = self.client.get("/projects/")
        self.assertContains(response, "Shafter Christmas Store")
        self.assertContains(response, "Shafter Little Free Library Network")
        self.assertContains(response, "Friends of the Shafter Library")
        self.assertContains(response, "NeighborLab")
        self.assertContains(response, "Coming Soon!")
        self.assertNotContains(response, 'class="logo-slot"')
        self.assertContains(response, "https://www.shafterchristmasstore.com/")
        self.assertContains(response, "https://www.shafterlearning.com/friends-newsletter")
        self.assertNotContains(response, "Día del Niño")
        html = response.content.decode()
        neighbor = html.split("NeighborLab", 1)[1]
        self.assertNotIn("http", neighbor)

    def test_projects_page_in_spanish(self):
        self.client.cookies["lang"] = "es"
        response = self.client.get("/projects/")
        self.assertContains(response, "Proyectos")
        self.assertContains(response, "Tienda de Navidad de Shafter")
        self.assertContains(response, "¡Próximamente!")
        self.assertContains(response, ">Donar<")

    def test_posts_are_newest_first_and_drafts_stay_hidden(self):
        older = Post.objects.create(
            title_en="Older note",
            title_es="Nota anterior",
            body_en="The first line.",
            body_es="La primera línea.",
            slug="older-note",
            status=Post.PUBLISHED,
            published_at=timezone.now() - timedelta(days=3),
        )
        Post.objects.create(
            title_en="Secret draft",
            title_es="Borrador",
            body_en="Hidden.",
            body_es="Oculto.",
            status=Post.DRAFT,
        )
        newer = Post.objects.create(
            title_en="Newer note",
            title_es="Nota nueva",
            body_en="The newer line.",
            body_es="La línea nueva.",
            slug="newer-note",
            status=Post.PUBLISHED,
            published_at=timezone.now(),
        )
        listing = self.client.get("/posts/")
        html = listing.content.decode()
        self.assertLess(html.find("Newer note"), html.find("Older note"))
        self.assertNotContains(listing, "Secret draft")
        self.assertContains(self.client.get(f"/posts/{newer.slug}/"), "The newer line.")
        self.assertEqual(self.client.get("/posts/not-a-post/").status_code, 404)
        self.assertEqual(self.client.get(f"/posts/{older.slug}/").status_code, 200)
        empty = Client()
        Post.objects.all().delete()
        self.assertContains(empty.get("/posts/"), "Nothing has been published yet.")

    def test_donate_page_uses_the_published_giving_lines(self):
        response = self.client.get("/donate/")
        self.assertContains(response, "553 Padre Ave.")
        self.assertContains(response, "paypal.com")
        self.assertContains(response, "use the payment link below")
        self.assertContains(response, "Make the check payable")


class EditorTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.today = timezone.localdate()
        User = get_user_model()
        self.editor = User.objects.create_user("editor", password="editor-pass-1", is_staff=True)
        self.other = User.objects.create_user("neighbor", password="neighbor-pass-1", is_staff=False)

    def test_the_editor_is_closed_until_a_staff_member_signs_in(self):
        anonymous = self.client.get("/editor/")
        self.assertEqual(anonymous.status_code, 302)
        self.assertIn("/editor/login/", anonymous["Location"])
        self.assertIn("next=", anonymous["Location"])
        self.client.force_login(self.other)
        self.assertEqual(self.client.get("/editor/").status_code, 403)
        self.client.logout()
        rejected = self.client.post(
            "/editor/login/",
            {"username": "neighbor", "password": "neighbor-pass-1"},
        )
        self.assertContains(rejected, "cannot edit")
        signed_in = self.client.post(
            "/editor/login/",
            {"username": "editor", "password": "editor-pass-1"},
        )
        self.assertRedirects(signed_in, "/editor/")

    def test_a_post_cannot_be_published_until_both_languages_are_filled(self):
        self.client.force_login(self.editor)
        draft = self.client.post(
            "/editor/posts/new/",
            {"action": "publish", "title_en": "Market night", "body_en": "We listened."},
        )
        post = Post.objects.get()
        self.assertRedirects(draft, f"/editor/posts/{post.pk}/")
        self.assertEqual(post.status, Post.DRAFT)
        self.assertIsNone(post.slug)
        self.assertEqual(self.client.get("/posts/").status_code, 200)
        self.assertNotContains(self.client.get("/posts/"), "Market night")
        published = self.client.post(
            f"/editor/posts/{post.pk}/",
            {
                "action": "publish",
                "title_en": "Market night",
                "title_es": "Noche de mercado",
                "body_en": "We listened.",
                "body_es": "Escuchamos.",
            },
        )
        self.assertRedirects(published, f"/editor/posts/{post.pk}/")
        post.refresh_from_db()
        self.assertEqual(post.status, Post.PUBLISHED)
        self.assertEqual(post.slug, "market-night")
        self.assertContains(self.client.get("/posts/market-night/"), "We listened.")
        self.client.cookies["lang"] = "es"
        self.assertContains(self.client.get("/posts/market-night/"), "Escuchamos.")

    def test_a_photo_needs_a_description_in_both_languages(self):
        self.client.force_login(self.editor)
        response = self.client.post(
            "/editor/posts/new/",
            {
                "action": "publish",
                "title_en": "Market night",
                "title_es": "Noche de mercado",
                "body_en": "We listened.",
                "body_es": "Escuchamos.",
                "image": png_upload(),
            },
        )
        post = Post.objects.get()
        self.assertRedirects(response, f"/editor/posts/{post.pk}/")
        self.assertEqual(post.status, Post.DRAFT)
        published = self.client.post(
            f"/editor/posts/{post.pk}/",
            {
                "action": "publish",
                "title_en": "Market night",
                "title_es": "Noche de mercado",
                "body_en": "We listened.",
                "body_es": "Escuchamos.",
                "image_alt_en": "Neighbors at the evening market.",
                "image_alt_es": "Vecinos en el mercado de la tarde.",
            },
        )
        self.assertRedirects(published, f"/editor/posts/{post.pk}/")
        post.refresh_from_db()
        self.assertEqual(post.status, Post.PUBLISHED)
        page = self.client.get("/posts/market-night/")
        self.assertContains(page, "Neighbors at the evening market.")
        self.assertContains(page, "<img")

    def test_overlapping_question_dates_are_not_saved(self):
        schedule("Already up", self.today, self.today + timedelta(days=3))
        self.client.force_login(self.editor)
        response = self.client.post(
            "/editor/questions/new/",
            {
                "action": "publish",
                "prompt_en": "A clash",
                "prompt_es": "Un choque",
                "starts_on": self.today.isoformat(),
                "ends_on": (self.today + timedelta(days=1)).isoformat(),
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Nothing was saved")
        self.assertEqual(Question.objects.count(), 1)
        home = self.client.get("/")
        self.assertContains(home, "Already up")
        self.assertNotContains(home, "A clash")

    def test_a_question_publishes_and_the_readout_downloads(self):
        self.client.force_login(self.editor)
        created = self.client.post(
            "/editor/questions/new/",
            {
                "action": "publish",
                "prompt_en": "What should neighbors know?",
                "prompt_es": "¿Qué deben saber los vecinos?",
                "starts_on": self.today.isoformat(),
                "ends_on": self.today.isoformat(),
            },
        )
        question = Question.objects.get()
        self.assertRedirects(created, f"/editor/questions/{question.pk}/")
        self.assertEqual(question.status, Question.PUBLISHED)
        self.client.logout()
        resident = Client()
        resident.post("/answer/", {"answer": "The park lights.", "question": question.pk})
        self.assertEqual(resident.get(f"/editor/questions/{question.pk}/answers/").status_code, 302)
        self.client.force_login(self.editor)
        readout = self.client.get(f"/editor/questions/{question.pk}/answers/")
        self.assertContains(readout, "The park lights.")
        spreadsheet = self.client.get(f"/editor/questions/{question.pk}/answers.csv")
        self.assertEqual(spreadsheet["Content-Type"], "text/csv")
        self.assertContains(spreadsheet, "The park lights.")
        self.assertContains(spreadsheet, "submitted_at_pacific")
        self.assertNotContains(self.client.get("/"), "The park lights.")

    def test_how_to_give_changes_wait_for_both_languages(self):
        self.client.force_login(self.editor)
        self.client.post(
            "/editor/giving/",
            {
                "action": "draft",
                "draft_address_en": "Listen To Shafter, Inc.\n1 New Street\nShafter, CA 93263",
                "draft_address_es": "",
                "draft_check_note_en": "Make the check payable to Listen To Shafter, Inc.",
                "draft_check_note_es": "Haga el cheque a nombre de Listen To Shafter, Inc.",
                "draft_payment_url": "https://example.com/give",
                "draft_payment_label_en": "Give online",
                "draft_payment_label_es": "Donar en línea",
            },
        )
        self.assertContains(self.client.get("/donate/"), "553 Padre Ave.")
        self.assertNotContains(self.client.get("/donate/"), "1 New Street")
        rejected = self.client.post(
            "/editor/giving/",
            {
                "action": "publish",
                "draft_address_en": "Listen To Shafter, Inc.\n1 New Street\nShafter, CA 93263",
                "draft_address_es": "",
                "draft_check_note_en": "Make the check payable to Listen To Shafter, Inc.",
                "draft_check_note_es": "Haga el cheque a nombre de Listen To Shafter, Inc.",
                "draft_payment_url": "javascript:alert(1)",
                "draft_payment_label_en": "Give online",
                "draft_payment_label_es": "Donar en línea",
            },
        )
        self.assertEqual(rejected.status_code, 200)
        self.assertContains(rejected, "https://")
        self.assertContains(self.client.get("/donate/"), "553 Padre Ave.")
        self.client.post(
            "/editor/giving/",
            {
                "action": "publish",
                "draft_address_en": "Listen To Shafter, Inc.\n1 New Street\nShafter, CA 93263",
                "draft_address_es": "Listen To Shafter, Inc.\n1 New Street\nShafter, CA 93263",
                "draft_check_note_en": "Payable to Listen To Shafter, Inc.",
                "draft_check_note_es": "A nombre de Listen To Shafter, Inc.",
                "draft_payment_url": "https://example.com/give",
                "draft_payment_label_en": "Give online",
                "draft_payment_label_es": "Donar en línea",
            },
        )
        page = self.client.get("/donate/")
        self.assertContains(page, "1 New Street")
        self.assertContains(page, "Payable to Listen To Shafter, Inc.")
        self.assertContains(page, "https://example.com/give")
        self.assertNotContains(page, "553 Padre Ave.")
        self.client.cookies["lang"] = "es"
        spanish = self.client.get("/donate/")
        self.assertContains(spanish, "Donar en línea")
        self.assertTrue(Giving.objects.filter(pk=1).exists())
