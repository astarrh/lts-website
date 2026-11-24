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
        "nav_projects": "Projects",
        "nav_about": "About",
        "nav_posts": "Posts",
        "projects_title": "Projects",
        "projects_intro": "Listen to Shafter currently operates a few long-term programs.",
        "logo_placeholder": "Logo",
        "donate": "Donate",
        "lang_en": "EN",
        "lang_es": "ES",
        "lang_en_label": "English",
        "lang_es_label": "Español",
        "kicker": "Current Question",
        "answer_label": "Your answer",
        "submit": "Submit",
        "thanks": "Thank you. We have your answer on this browser, so refreshing the page will not send it twice.",
        "error": "Write an answer before submitting.",
        "work_title": "The work",
        "home_title": "Our Organization",
        "intro": "Listen to Shafter was founded in 2018 with the idea that civic participation is necessary for lasting positive change in our community. Our own work on literacy, education, and public participation takes shape from our conversations with our neighbors. Our long-term work revolves around the following aims:",
        "aims": [
            (
                "Name Community Strengths",
                "Understanding what is already good about Shafter gives us a place to start from.",
            ),
            (
                "Support Local Leaders",
                "Helping to provide clearer information for people making decisions for our town.",
            ),
            (
                "Recognize Hardships",
                "Refusing to shy away from the difficulties residents are living with and having conversations about what could be improved.",
            ),
            (
                "Connecting Helpers",
                "Bringing together neighbors, students, volunteers, and anyone ready to take part.",
            ),
            (
                "Listen to Businesses",
                "Our shop owners have unique perspectives on the community and the challenges it is facing.",
            ),
        ],
        "about_title": "About",
        "mission": "Listen to Shafter was founded in 2018. We work on literacy and education for children and young people, and on public participation for teens and adults. Programs emerge from, and are regulated by, conversations we have with our neighbors.",
        "photo_alt": "Neighbors and children drawing with chalk on a sidewalk in Shafter.",
        "posts_title": "Posts",
        "posts_intro": "Notes from the work, newest first.",
        "posts_empty": "Nothing has been published yet.",
        "back_posts": "All posts",
        "missing_title": "That page is not on this site",
        "missing_body": "The link may be old. The posts we have published are listed here.",
        "donate_title": "Donate",
        "donate_lead": "A gift supports listening in Shafter, and the work that comes out of those conversations.",
        "supports_title": "What a gift supports",
        "supports": [
            "Turning conversations with neighbors into information local leaders can use.",
            "Developing innovative ways to connect with more people who live and work here.",
            "The ordinary cost of running Listen to Shafter.",
        ],
        "tax": "Listen to Shafter, Inc. is a registered 501(c)(3). Gifts are tax deductible.",
        "how_title": "How to give",
        "how_lead": "Mail a check, or use the payment link we already have. Monthly gifts and one-time gifts are both welcome. This page does not charge a card.",
        "mail_label": "Mail a check to",
        "paypal": "Give through PayPal",
        "paypal_note": "That link opens the payment page.",
        "footer_place": "Shafter, California",
        "footer_email": "contact@listentoshafter.org",
    },
    "es": {
        "html_lang": "es",
        "skip": "Saltar al contenido",
        "nav_label": "Secciones",
        "nav_home": "Inicio",
        "nav_projects": "Proyectos",
        "nav_about": "Nosotros",
        "nav_posts": "Publicaciones",
        "projects_title": "Proyectos",
        "projects_intro": "Actualmente, Listen to Shafter mantiene algunos programas a largo plazo.",
        "logo_placeholder": "Logo",
        "donate": "Donar",
        "lang_en": "EN",
        "lang_es": "ES",
        "lang_en_label": "English",
        "lang_es_label": "Español",
        "kicker": "Pregunta actual",
        "answer_label": "Su respuesta",
        "submit": "Enviar",
        "thanks": "Gracias. Guardamos su respuesta en este navegador, así que actualizar la página no la envía otra vez.",
        "error": "Escriba una respuesta antes de enviar.",
        "work_title": "El trabajo",
        "home_title": "Nuestra organización",
        "intro": "Listen to Shafter se fundó en 2018 con la idea de que la participación cívica es necesaria para lograr un cambio positivo y duradero en nuestra comunidad. Nuestro trabajo de alfabetización, educación y participación pública toma forma a partir de nuestras conversaciones con los vecinos. Nuestro trabajo a largo plazo gira en torno a los siguientes objetivos:",
        "aims": [
            (
                "Nombrar las fortalezas de la comunidad",
                "Entender lo que ya es bueno en Shafter nos da un punto de partida.",
            ),
            (
                "Apoyar a quienes lideran localmente",
                "Ayudar a ofrecer información más clara a las personas que toman decisiones para nuestro pueblo.",
            ),
            (
                "Reconocer las dificultades",
                "No evitar las dificultades que viven los residentes y conversar sobre lo que se podría mejorar.",
            ),
            (
                "Conectar a quienes ayudan",
                "Reunir a vecinos, estudiantes, voluntarios y cualquier persona lista para participar.",
            ),
            (
                "Escuchar a los negocios",
                "Los dueños de nuestros negocios tienen perspectivas únicas sobre la comunidad y los retos que enfrenta.",
            ),
        ],
        "about_title": "Nosotros",
        "mission": "Listen to Shafter se fundó en 2018. Trabajamos en la alfabetización y la educación de niños y jóvenes, y en la participación pública de adolescentes y adultos. Los programas nacen de las conversaciones que tenemos con nuestros vecinos, y se guían por ellas.",
        "photo_alt": "Vecinos y niños dibujando con tiza en una banqueta de Shafter.",
        "posts_title": "Publicaciones",
        "posts_intro": "Notas del trabajo, de la más reciente a la más antigua.",
        "posts_empty": "Todavía no hay publicaciones.",
        "back_posts": "Todas las publicaciones",
        "missing_title": "Esa página no está en este sitio",
        "missing_body": "Puede que el enlace sea viejo. Aquí están las publicaciones que sí tenemos.",
        "donate_title": "Donar",
        "donate_lead": "Un donativo apoya la escucha en Shafter, y el trabajo que sale de esas conversaciones.",
        "supports_title": "Lo que apoya un donativo",
        "supports": [
            "Convertir las conversaciones con los vecinos en información que los líderes locales puedan usar.",
            "Desarrollar formas innovadoras de conectar con más personas que viven y trabajan aquí.",
            "El costo ordinario de mantener Listen to Shafter.",
        ],
        "tax": "Listen to Shafter, Inc. es una organización 501(c)(3). Los donativos son deducibles de impuestos.",
        "how_title": "Cómo dar",
        "how_lead": "Envíe un cheque, o use el enlace de pago que ya tenemos. Sirven los donativos mensuales y los de una sola vez. Esta página no cobra una tarjeta.",
        "mail_label": "Envíe un cheque a",
        "paypal": "Donar por PayPal",
        "paypal_note": "Ese enlace abre la página de pago.",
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
            "en": "Katie Wiebe.",
            "es": "Katie Wiebe.",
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

PROGRAMS = [
    {
        "name": {
            "en": "Shafter Christmas Store",
            "es": "Tienda de Navidad de Shafter",
        },
        "paragraphs": {
            "en": [
                "The Christmas Store is a one-day shop for families who are having a hard year. Neighbors, churches, and businesses collect new toys for parents to select as gifts for their children at a steep discount.",
                "The store keeps its own website, for the date, for volunteers, and for gifts.",
            ],
            "es": [
                "La Tienda de Navidad es una tienda de un solo día para familias que están pasando un año difícil. Vecinos, iglesias y negocios reúnen juguetes nuevos para que los padres elijan regalos para sus hijos con un descuento grande.",
                "La tienda mantiene su propio sitio, para la fecha, para los voluntarios y para los regalos.",
            ],
        },
        "link": "https://www.shafterchristmasstore.com/",
        "link_label": {
            "en": "Visit the Christmas Store",
            "es": "Visitar la Tienda de Navidad",
        },
    },
    {
        "name": {
            "en": "Shafter Little Free Library Network",
            "es": "Red de Little Free Library de Shafter",
        },
        "paragraphs": {
            "en": [
                "The Little Free Library Network is a set of small book boxes around Shafter. Anyone may take or leave books as they wish.",
            ],
            "es": [
                "La red de Little Free Library es un conjunto de cajas pequeñas de libros en Shafter. Cualquier persona puede llevarse o dejar libros cuando quiera.",
            ],
        },
    },
    {
        "name": {
            "en": "Friends of the Shafter Library",
            "es": "Amigos de la Biblioteca de Shafter",
        },
        "paragraphs": {
            "en": [
                "Friends of the Shafter Library support the Shafter Library & Learning Center. They help with the life of the library, including a monthly newsletter about what is happening there.",
            ],
            "es": [
                "Los Amigos de la Biblioteca de Shafter apoyan el Shafter Library & Learning Center. Ayudan con la vida de la biblioteca, incluido un boletín mensual sobre lo que ocurre allí.",
            ],
        },
        "link": "https://www.shafterlearning.com/friends-newsletter",
        "link_label": {
            "en": "Read the Friends newsletter",
            "es": "Leer el boletín de los Amigos",
        },
    },
    {
        "name": {
            "en": "NeighborLab",
            "es": "NeighborLab",
        },
        "paragraphs": {
            "en": ["Coming Soon!"],
            "es": ["¡Próximamente!"],
        },
    },
]

