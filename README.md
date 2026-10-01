# Listen to Shafter

A look-and-feel demo for the new Listen to Shafter site, plus the decisions in [docs/planning-framework.md](docs/planning-framework.md). The 2018–2022 application stays in the private Bitbucket repository `astarrh/listen` as reference.

This demo is the public pages only: the Current Question, the work underneath it, a projects page for the four programs, about, two sample posts, and the donor page. There is no editor yet. Sample sentences are draft copy so the layout can be judged. The portraits and the sidewalk photograph are the ones the about page keeps.

Open [http://127.0.0.1:8741/](http://127.0.0.1:8741/) while the demo server is running. Add `?question=0` to see the homepage when no question covers today.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver 127.0.0.1:8741
```

Headings are Source Serif 4 and text is Source Sans 3. Both are stand-ins while the typefaces are still an open decision. The colors are the navy `#1C2331` and the gold `#C4A35A` from the plan.
