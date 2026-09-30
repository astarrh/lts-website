from datetime import date

MONTHS = {
    "en": (
        "",
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December",
    ),
    "es": (
        "",
        "enero",
        "febrero",
        "marzo",
        "abril",
        "mayo",
        "junio",
        "julio",
        "agosto",
        "septiembre",
        "octubre",
        "noviembre",
        "diciembre",
    ),
}


def format_date(value, lang):
    if lang == "es":
        return f"{value.day} de {MONTHS['es'][value.month]} de {value.year}"
    return f"{MONTHS['en'][value.month]} {value.day}, {value.year}"


COPY = {
    "en": {
        "html_lang": "en",
        "skip": "Skip to content",
        "nav_label": "Sections",
        "nav_home": "Home",
        "nav_about": "About",
        "nav_posts": "Posts",
        "donate": "Donate",
        "lang_en": "EN",
        "lang_es": "ES",
        "lang_en_label": "English",
        "lang_es_label": "Español",
        "kicker": "Current Question",
        "prompt": "What is one thing you want neighbors in Shafter to understand about the place you live?",
        "answer_label": "Your answer",
        "submit": "Submit",
        "thanks": "Thank you. We have your answer on this browser, so refreshing the page will not send it twice.",
        "error": "Write an answer before submitting.",
        "work_title": "The work",
        "home_title": "Listen to Shafter",
        "intro": "Listen to Shafter was founded in 2018. We ask before we tell. Work on literacy, education, and public participation takes shape from conversations with neighbors.",
        "aims": [
            (
                "Name community strengths",
                "What is already good about Shafter, so those strengths get used.",
            ),
            (
                "Support local leaders",
                "Clearer information for people making decisions here.",
            ),
            (
                "Name hardships",
                "The difficulties residents are living with, in their own words.",
            ),
            (
                "Connect people who want to help",
                "Neighbors, and anyone ready to take part.",
            ),
            (
                "Listen to businesses",
                "What shop owners and employers see from where they work.",
            ),
        ],
        "about_title": "About",
        "mission": "Listen to Shafter was founded in 2018. We work on literacy and education for children and young people, and on public participation for teens and adults. Programs start in conversation with neighbors, and they stay tied to what those conversations show.",
        "photo_alt": "Neighbors and children drawing with chalk on a sidewalk in Shafter.",
        "posts_title": "Posts",
        "posts_intro": "Notes from the work, newest first.",
        "back_posts": "All posts",
        "missing_title": "That page is not on this site",
        "missing_body": "The link may be old. The posts we have published are listed here.",
        "donate_title": "Donate",
        "donate_lead": "A gift supports listening in Shafter, and the work that comes out of those conversations.",
        "supports_title": "What a gift supports",
        "supports": [
            "Turning conversations with neighbors into information local leaders can use.",
            "Reaching more people who live and work here, including translation and ways to take part.",
            "The ordinary cost of running Listen to Shafter.",
        ],
        "tax": "Listen to Shafter, Inc. is a registered 501(c)(3). Gifts are tax deductible.",
        "how_title": "How to give",
        "how_lead": "Mail a check, or use the payment link we already have. Monthly gifts and one-time gifts are both welcome. This page does not charge a card.",
        "mail_label": "Mail a check to",
        "paypal": "Give through PayPal",
        "paypal_note": "That link opens PayPal.",
        "footer_place": "Shafter, California",
        "footer_email": "contact@listentoshafter.org",
    },
    "es": {
        "html_lang": "es",
        "skip": "Saltar al contenido",
        "nav_label": "Secciones",
        "nav_home": "Inicio",
        "nav_about": "Nosotros",
        "nav_posts": "Publicaciones",
        "donate": "Donar",
        "lang_en": "EN",
        "lang_es": "ES",
        "lang_en_label": "English",
        "lang_es_label": "Español",
        "kicker": "Pregunta actual",
        "prompt": "¿Qué quiere que sus vecinos en Shafter entiendan sobre el lugar donde vive?",
        "answer_label": "Su respuesta",
        "submit": "Enviar",
        "thanks": "Gracias. Guardamos su respuesta en este navegador, así que actualizar la página no la envía otra vez.",
        "error": "Escriba una respuesta antes de enviar.",
        "work_title": "El trabajo",
        "home_title": "Listen to Shafter",
        "intro": "Listen to Shafter se fundó en 2018. Preguntamos antes de explicar. El trabajo de alfabetización, educación y participación pública toma forma a partir de conversaciones con los vecinos.",
        "aims": [
            (
                "Nombrar las fortalezas de la comunidad",
                "Lo que ya es bueno en Shafter, para que esas fortalezas se usen.",
            ),
            (
                "Apoyar a quienes lideran localmente",
                "Información más clara para las personas que toman decisiones aquí.",
            ),
            (
                "Nombrar las dificultades",
                "Lo que los residentes están viviendo, en sus propias palabras.",
            ),
            (
                "Conectar a quien quiere ayudar",
                "Vecinos, y cualquier persona lista para participar.",
            ),
            (
                "Escuchar a los negocios",
                "Lo que ven quienes tienen una tienda o emplean gente en el pueblo.",
            ),
        ],
        "about_title": "Nosotros",
        "mission": "Listen to Shafter se fundó en 2018. Trabajamos en la alfabetización y la educación de niños y jóvenes, y en la participación pública de adolescentes y adultos. Los programas nacen de la conversación con los vecinos, y se mantienen atados a lo que esas conversaciones muestran.",
        "photo_alt": "Vecinos y niños dibujando con tiza en una banqueta de Shafter.",
        "posts_title": "Publicaciones",
        "posts_intro": "Notas del trabajo, de la más reciente a la más antigua.",
        "back_posts": "Todas las publicaciones",
        "missing_title": "Esa página no está en este sitio",
        "missing_body": "Puede que el enlace sea viejo. Aquí están las publicaciones que sí tenemos.",
        "donate_title": "Donar",
        "donate_lead": "Un donativo apoya la escucha en Shafter, y el trabajo que sale de esas conversaciones.",
        "supports_title": "Lo que apoya un donativo",
        "supports": [
            "Convertir las conversaciones con los vecinos en información que los líderes locales puedan usar.",
            "Llegar a más personas que viven y trabajan aquí, incluida la traducción y las formas de participar.",
            "El costo ordinario de mantener Listen to Shafter.",
        ],
        "tax": "Listen to Shafter, Inc. es una organización 501(c)(3). Los donativos son deducibles de impuestos.",
        "how_title": "Cómo dar",
        "how_lead": "Envíe un cheque, o use el enlace de pago que ya tenemos. Sirven los donativos mensuales y los de una sola vez. Esta página no cobra una tarjeta.",
        "mail_label": "Envíe un cheque a",
        "paypal": "Donar por PayPal",
        "paypal_note": "Ese enlace abre PayPal.",
        "footer_place": "Shafter, California",
        "footer_email": "contact@listentoshafter.org",
    },
}

PEOPLE = [
    {
        "name": "Katie Wiebe",
        "role": {"en": "Co-founder and director", "es": "Cofundadora y directora"},
        "image": "photo/bio_katie.jpg",
        "alt": {
            "en": "Katie Wiebe outside a corrugated building.",
            "es": "Katie Wiebe afuera de un edificio de lámina.",
        },
        "flip": False,
        "paragraphs": {
            "en": [
                "Katie Wiebe has lived and worked in Shafter for more than 15 years. Before co-founding Listen to Shafter, she worked with the Shafter Christmas Store and the Little Free Library network. She works on childhood literacy, and on ways for children and families to learn in the community.",
                "The Shafter Chamber of Commerce named her Citizen of the Year in 2021. She has a degree in Liberal Studies from Fresno Pacific. She works part-time at Grimmway Academy Shafter as a literacy champion, teaches at the Shafter Learning Center when she can, and is raising three boys with her husband, John Wiebe.",
            ],
            "es": [
                "Katie Wiebe lleva más de 15 años viviendo y trabajando en Shafter. Antes de cofundar Listen to Shafter, participó en la Tienda de Navidad de Shafter y en la red de Little Free Library. Su trabajo se centra en la alfabetización infantil y en formas de que los niños y las familias aprendan dentro de la comunidad.",
                "La Cámara de Comercio de Shafter la nombró Ciudadana del Año en 2021. Tiene un título en Liberal Studies de Fresno Pacific. Trabaja medio tiempo en Grimmway Academy Shafter como promotora de la alfabetización, enseña en el Shafter Learning Center cuando puede, y cría a tres hijos con su esposo, John Wiebe.",
            ],
        },
    },
    {
        "name": "Melissa Bergen",
        "role": {"en": "Co-founder and director", "es": "Cofundadora y directora"},
        "image": "photo/bio_melissa.jpg",
        "alt": {
            "en": "Melissa Bergen in a graduation cap.",
            "es": "Melissa Bergen con un birrete de graduación.",
        },
        "flip": True,
        "paragraphs": {
            "en": [
                "Melissa Bergen grew up in Shafter. Before Listen to Shafter, she and Katie worked on community projects together, and Melissa did pastoral work for Iglesia Compañerismo Cristiano. Much of her work has been connecting parts of town that do not often meet.",
                "She grew up at the Cotton Research Station, now a historical landmark. She works as a community development specialist for Self-Help Enterprises. She holds a master’s degree in Community Leadership and Transformation from Fresno Pacific Biblical Seminary.",
            ],
            "es": [
                "Melissa Bergen creció en Shafter. Antes de Listen to Shafter, trabajó con Katie en varios proyectos comunitarios y hizo trabajo pastoral en Iglesia Compañerismo Cristiano. Gran parte de su labor ha sido conectar partes del pueblo que casi no se encuentran.",
                "Creció en la Cotton Research Station, hoy un sitio histórico. Trabaja como especialista en desarrollo comunitario para Self-Help Enterprises. Tiene una maestría en Community Leadership and Transformation del Fresno Pacific Biblical Seminary.",
            ],
        },
    },
    {
        "name": "Adam Starrh",
        "role": {"en": "Co-founder and director", "es": "Cofundador y director"},
        "image": "photo/bio_adam.jpg",
        "alt": {
            "en": "Adam Starrh under a tree.",
            "es": "Adam Starrh bajo un árbol.",
        },
        "flip": False,
        "paragraphs": {
            "en": [
                "Adam Starrh grew up in a Shafter farming family. He wants neighbors involved at the start of any plan that affects the town, and he wants that work to show results people can see.",
                "He earned an MBA in economic development from Eastern University. The program covered business, community development, community research, anthropology, and program planning. He came home to use that training here.",
            ],
            "es": [
                "Adam Starrh creció en una familia agricultora de Shafter. Quiere que los vecinos participen desde el principio en cualquier plan que afecte al pueblo, y que ese trabajo muestre resultados que la gente pueda ver.",
                "Obtuvo un MBA en desarrollo económico de Eastern University. El programa cubrió administración de empresas, desarrollo comunitario, investigación comunitaria, antropología y planificación de programas. Regresó para usar esa formación aquí.",
            ],
        },
    },
]

POSTS = [
    {
        "slug": "what-we-ask-first",
        "date": date(2026, 9, 18),
        "title": {"en": "What we ask first", "es": "Lo que preguntamos primero"},
        "paragraphs": {
            "en": [
                "When you open this site and a question is up, that question is the first thing you see. That is on purpose. Listen to Shafter asks before it explains itself.",
                "The question stays up for the dates we set. If today falls outside that range, the question is simply gone, and the page starts with the work.",
                "You can answer without an account. One answer stays with this browser, so a refresh does not file a second one.",
            ],
            "es": [
                "Cuando abre este sitio y hay una pregunta, esa pregunta es lo primero que ve. Es a propósito. Listen to Shafter pregunta antes de explicarse.",
                "La pregunta permanece durante las fechas que fijamos. Si hoy queda fuera de ese rango, la pregunta simplemente no está, y la página empieza con el trabajo.",
                "Puede responder sin una cuenta. Una respuesta queda en este navegador, así que actualizar la página no registra una segunda.",
            ],
        },
    },
    {
        "slug": "where-a-gift-goes",
        "date": date(2026, 8, 4),
        "title": {"en": "Where a gift goes", "es": "A dónde va un donativo"},
        "paragraphs": {
            "en": [
                "A gift to Listen to Shafter pays for the ordinary part of listening: translation, materials, small gatherings, and the time it takes to turn what neighbors say into something a local leader can use.",
                "It also helps with the cost of keeping the organization going. Listen to Shafter, Inc. is a 501(c)(3), and gifts are tax deductible.",
                "The Donate button in the header opens the ways to give: a check mailed to Padre Avenue, or the payment link we already use. This site does not charge a card.",
            ],
            "es": [
                "Un donativo a Listen to Shafter paga la parte ordinaria de escuchar: traducción, materiales, reuniones pequeñas, y el tiempo que toma convertir lo que dicen los vecinos en algo que un líder local pueda usar.",
                "También ayuda con el costo de mantener la organización. Listen to Shafter, Inc. es una 501(c)(3), y los donativos son deducibles de impuestos.",
                "El botón Donar del encabezado abre las formas de dar: un cheque enviado a Padre Avenue, o el enlace de pago que ya usamos. Este sitio no cobra una tarjeta.",
            ],
        },
    },
]

ADDRESS = ("Listen To Shafter, Inc.", "553 Padre Ave.", "Shafter, CA 93263")

PAYPAL_URL = "https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&hosted_button_id=S6PXTEXMBEW3S&source=url"
