from django.test import Client, TestCase


class DemoPagesTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_home_shows_question_and_donate_button(self):
        response = self.client.get("/")
        self.assertContains(response, "Current Question")
        self.assertContains(response, "What is one thing")
        self.assertContains(response, 'class="button button-light donate"')
        self.assertContains(response, ">Donate<")

    def test_quiet_home_opens_on_the_work(self):
        response = self.client.get("/?question=0")
        self.assertNotContains(response, "Current Question")
        self.assertContains(response, "We ask before we tell")
        self.assertContains(response, ">Donate<")

    def test_spanish_switches_the_whole_page(self):
        self.client.cookies["lang"] = "es"
        response = self.client.get("/")
        self.assertContains(response, "Pregunta actual")
        self.assertContains(response, ">Donar<")
        self.assertContains(response, '<html lang="es">')

    def test_answer_is_kept_on_this_browser(self):
        response = self.client.post("/answer/", {"answer": "The evening market."})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.cookies["answered"].value, "1")
        home = self.client.get("/")
        self.assertContains(home, "Thank you")
        self.assertNotContains(home, "<textarea")

    def test_blank_answer_stays_on_the_question(self):
        response = self.client.post("/answer/", {"answer": "   "})
        self.assertRedirects(response, "/?error=1")
        home = self.client.get("/?error=1")
        self.assertContains(home, "Write an answer")
        self.assertContains(home, "<textarea")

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
        self.assertContains(response, 'class="logo-slot"', count=4)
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

    def test_posts_are_newest_first(self):
        response = self.client.get("/posts/")
        html = response.content.decode()
        self.assertLess(html.find("What we ask first"), html.find("Where a gift goes"))

    def test_post_and_missing_post(self):
        found = self.client.get("/posts/what-we-ask-first/")
        self.assertContains(found, "asks before it explains itself")
        missing = self.client.get("/posts/not-a-post/")
        self.assertEqual(missing.status_code, 404)
        self.assertContains(missing, "That page is not on this site", status_code=404)

    def test_donate_page_has_address_and_does_not_charge_here(self):
        response = self.client.get("/donate/")
        self.assertContains(response, "553 Padre Ave.")
        self.assertContains(response, "paypal.com")
        self.assertContains(response, "does not charge a card")
