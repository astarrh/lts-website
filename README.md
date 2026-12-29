# Listen to Shafter

The first version of the new Listen to Shafter site. Residents can read the work in English or Spanish. When a Current Question covers today, it is the first screen. Donors have a page, opened from the Donate button in the header. An editor can publish posts, schedule that question, download the answers, and update how to give.

The decisions are in [docs/planning-framework.md](docs/planning-framework.md). The 2018–2022 application stays in the private Bitbucket repository `astarrh/listen` as reference. Do not copy its settings or fixture file into this project.

Typefaces are stand-ins (Source Serif 4 and Source Sans 3). The colors are navy `#1C2331` and gold `#C4A35A`. The header, the footer, and the home page use the megaphone logo from the previous site. Program logos are empty boxes until that artwork is chosen. The web host is still an open decision.

## Run it locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 127.0.0.1:8741
```

Open [http://127.0.0.1:8741/](http://127.0.0.1:8741/). With no question scheduled, the site opens on the work. Posts are empty until an editor publishes one. The donor page starts with the Padre Avenue address and the PayPal link the old site already used.

Create the editor account once. The password stays in the environment for that command and is not written into the repository.

```bash
EDITOR_PASSWORD='choose-a-password' python manage.py create_editor
```

Then sign in at [http://127.0.0.1:8741/editor/](http://127.0.0.1:8741/editor/). The editor can:

1. Write a post, save a draft, and publish it once English and Spanish are both filled in. One photo is optional.
2. Schedule the Current Question with a start date and an end date. Overlapping ranges are rejected.
3. Open a readout of answers and download the same list as a spreadsheet.
4. Change the donor page lines for the address, the check, and the payment link.

A second login, if you ever need one, is created on the host. There is no screen for inviting an editor.

## Tests

```bash
python manage.py test pages
```

## A public host

SQLite is the local database. Set `DATABASE_URL` to a PostgreSQL URL and the site uses that instead. Set `DJANGO_SECRET_KEY` before anyone can open the site, and set `DJANGO_DEBUG=0`. Set `EDITOR_PASSWORD` before `python manage.py migrate` so the editor account is created on that host. Uploaded photos are stored on the server's disk under `media/`.

The public pages send `noindex` until you decide the site should be found by search engines.
