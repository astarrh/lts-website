# Planning framework

This is the list of decisions to settle before writing the new site. Each one has a proposed answer drawn from the current Listen to Shafter site and from the goal of letting a non-technical person run it. Change any proposal that is wrong. Building starts from the first-version list at the bottom, and from nothing else.

## Already decided

- The new site’s code lives in a GitHub repository. Bitbucket `astarrh/listen` stays private and is only a reference for the old app. GitHub is the source repository. Where the public site is served is still a separate choice.
- The old application is not upgraded in place.
- The site is for community residents. Its job is to share the work. Donors have a page of their own, reached by a Donate button in the header on every screen.
- A person who does not write code can write posts, schedule the Current Question, and read the answers. Home, about, and the donor page are part of the site, and changing them is development work, except the lines that say how to give.
- A full survey, with many questions and access codes, is a separate application. It is not part of this site.
- When a Current Question covers today, it is the first thing on the site and it takes the opening view. Listening comes before the rest of the page. When none covers today, the site opens on the work, with no empty question area.
- The public site uses one visual system on every page.
- There is no program manager. Shafter Christmas Store and Friends of the Shafter Library have their own websites. Shafter Little Free Library Network and NeighborLab need their own builds, so adding or removing them is development work.
- The theme starts from the current footer blue, `#1C2331`, with a muted gold used only as a small accent.

## Decide in this order

Later choices depend on earlier ones. Skip ahead and the first version will grow back into the old site.

### 1. Who is it for right now?

The current site tries to serve residents, staff, newsletter subscribers, donors, blog readers, project followers, and a researcher team that codes written answers by consensus.

**Decided.** Residents first. The site shares the work with them. Donors are the second audience, and they get a page rather than a detour through the resident pages.

A staff editor writes the posts and runs the Current Question. A resident can answer that question when one is scheduled. Residents and donors do not need accounts.

The researcher role stays out. Coding written answers was its own product, and it leaves with the survey application.

### 2. What must a staff editor do with no help?

The old staff screen offers Surveys, Projects, Networks, Blog, Newsletter, and Question of the Week. Surveys and Blog go somewhere. The other four tiles do nothing. Homepage sentences, donate copy, and signup copy live in numbered slots. Project photos on the homepage are pasted into the template. That is why the theme drifts and why small edits need a developer.

**Decided.** The editor does three things, on a phone-sized screen as well as a laptop:

1. Write a post: title, body, one image, and Spanish text. Save a draft, then publish.
2. Schedule the Current Question. It has a prompt in English and Spanish, a start date, and an end date. It is not tied to a calendar week.
3. Open a readout of answers for any scheduled question: the words people wrote, and when. Download that readout as a spreadsheet.

One narrow extra stays, because it goes stale without a redesign. On the donor page, the editor can change the lines that say how to give: the mailing address, the note about a check, and a link to a processor you already use, in English and Spanish. What a gift supports stays with the rest of that page.

Home, about, and the rest of the donor page are written when the site is built. A new director, a new portrait, or a rewritten mission is a developer edit. There is no screen for editing an arbitrary page, and no screen for inviting another editor. A second login, if you ever need one, is created with the accounts on the host.

If a task is not on that list, it waits.

### 3. What is the first version?

The old product also has newsletters, a blog, project pages with events, a donate page, a contact log, and the researcher coding desk. The homepage project row is four pictures pasted into the template: Christmas Store, Día del Niño, Neighborhood Surveys, and Little Free Library.

**Proposal.** The first version shares the work, keeps a Current Question in front when one is scheduled, and gives donors a page.

| In the first version | A separate effort, when its own steps are written down |
| --- | --- |
| Home, about, the projects page, and the donor page, written with the site | The survey application: many questions, a link or a code, and reviewing a whole survey |
| Posts an editor can publish | Little Free Library Network |
| The Current Question, with start and end dates, and a readout of answers | NeighborLab |
| On the donor page, editor-editable lines for how to give | Newsletter, a payment flow, and the Networks tool: event attendance and a private map of community relationships |
| English and Spanish on the posts, the Current Question, and those give-by lines | |
| An editor login for that work | |

Home still explains the work: name community strengths, support local leaders with better information, name hardships, connect people who want to help, and listen to businesses. That copy is written with the site.

A screen for adding and removing programs is not in either column. A multi-question survey is not part of this site.

### 3a. Where the programs live

These programs stay on the list so the first version does not quietly rebuild them.

| Program | What happens |
| --- | --- |
| Shafter Christmas Store | Stays on its own website. This site can mention it with a normal link, written into the page with the site. |
| Friends of the Shafter Library | Will have its own website. Same as the Christmas Store: a link, when the address exists. |
| Shafter Little Free Library Network | Needs its own feature. That is a separate build, after the steps are written down. |
| NeighborLab | Same as the Little Free Library Network. |

The first version has a projects page that names these four, in a two-by-two grid. Each logo is a normal size and sits to the left of that program’s text, including on a phone. It is written with the site, the same way home and about are. The Christmas Store links to its own website. Friends of the Shafter Library links to the newsletter they publish with the library. The Little Free Library Network is introduced there. NeighborLab is named, and its description is “Coming Soon!” Their own tools stay a later build.

Día del Niño and Neighborhood Surveys are pictures on the current homepage. They are not carried over.

There is no shared program record. Little Free Library Network and NeighborLab do not share a setup, so a manager cannot add or remove them without development work. Building a manager for that would only wrap the same technical job.

### 3b. The Current Question

The old site calls this the Question of the Week. The name goes. A question can run for a few days or for a month. It is the Current Question.

Opening the site on that question is intentional. Listen to Shafter asks before it tells. When a question covers today, it takes the first screen: the prompt, a place to answer, and nothing else competing with it. The rest of the site comes after.

**Rules**

- The editor writes the prompt in English and Spanish and sets a start date and an end date. It cannot be published without both dates.
- Two ranges cannot overlap. The editor gets a clear message and the new one is not saved.
- A resident can answer without an account. One answer is tied to the browser, so a refresh does not file a second one.
- The editor opens a readout for that question, or for an earlier one: each answer, and the time it arrived. They can download the same list as a spreadsheet. There is no coding, no scoring, and no chart.
- When today falls in no range, the question is absent. The site opens on the work. There is no empty box, no “check back” line, and no layout waiting for a prompt that is not there.

A survey with many questions, access codes, and a builder stays a separate application. This site does not grow one in disguise.

### 3c. Networks, later

The Networks tile on the old staff screen was the door into Contacts. That app mixed two jobs: tracking who attended an event and what they contributed, and mapping people in town so you could see who to connect.

The part that exists is a private contact book. A person can have a name, phone, email, address, neighborhood, and projects. A log on that person can record notes, hours, dollars, an event, and whether the conversation went well. The contact card also shows relations, such as “Sister to Rafael Gomez,” but those lines are written into the template. Nothing in the database links one person to another.

Both jobs would help later. Neither is part of this version. When they are built, they stay a private tool for an editor. They are not a public page.

### 4. What is the donor page?

Donors are part of the audience, and the way to give should not be a payment form buried in the first version.

**Decided.** A Donate button sits in the header on every screen, including the phone layout and the screen where a Current Question takes the first view. The header stays visible there. The button is part of the site chrome, and the question still has the rest of that first screen to itself. The label is Donate in English and Donar in Spanish, and it is written with the site. The button opens the donor page. It does not start a payment.

The donor page says what a gift supports and how to give it: an address, a check, or a link to a processor you already use. The editor can change those how-to-give lines, because an address or a payment link changes without a new design. The sentences about what a gift supports are written with the site. The page does not charge a card and does not create a donor account.

### 5. How is bilingual copy handled?

The current site mixes Django translations, a Spanish field on some survey text, and a language toggle that does not cover every screen. Some error messages have the languages swapped.

**Proposal.** English and Spanish are both required before a post or a Current Question can be published, and before a change to the how-to-give lines goes live. The editor sees the two languages side by side. Home, about, and the rest of the donor page are written in both languages when the site is built. The public site has one control that switches the whole page. A draft may be saved with one language missing. Publish stays disabled until both are filled in.

**Say if this is wrong.** If some pages are English-only, the rule becomes “Spanish is optional, and the language switch hides anything that has no Spanish text.”

### 6. What should it look like?

The current pages do not share a system. The marketing pages, the survey app, the staff tools, and the email templates were built at different times, with different type, color, and spacing. Several homepage images are embedded in the page itself, including one loaded from a search-result thumbnail.

**Proposal.** The palette is the town’s blue and gold, held back so the pages stay quiet.

The blue is the one already in the footer, `#1C2331`. It is a deep navy, not a bright link blue. It is the header, the footer, the headings, and the buttons on the white page. Button text on those page buttons is white.

The Donate button is the exception, because it sits on the navy header. It is a white button with navy text, so it reads as a button against that bar. Gold still does not fill it.

The gold is `#C4A35A`, a muted shade rather than a bright yellow. It shows up in a few places only: a short rule, the hover on a header link, and the focus outline. It does not fill a section, a button, or a banner. It is also too light to use as paragraph text on a white page, so body text stays navy.

The page background is white. Photography, when a page has any, is a picture you have rights to. The current homepage images are not reused.

One typeface for headings and one for text are still open. The organization logo is the megaphone mark from the previous site. It sits in the header and the footer. The four program logos are still empty boxes.

The homepage has two finished shapes. With a Current Question, the first screen is the prompt and the answer field, in the navy, and the rest of the site follows. The header, with the Donate button, stays above that screen. With no Current Question, that screen is gone and the page begins with the work. Posts are ordinary reading pages, listed newest first. Home, the donor page, and a post share one reading shape. The about page keeps its own sequence. A published post uses that reading shape, so it looks like the draft.

**Say if this is wrong.** If `#C4A35A` feels too brown or too quiet next to the navy, the next step is a different gold, still used in those same small places.

### 6a. What happens to the about page?

The about page is the one current layout worth keeping. It runs in a straight line: a town photograph, a statement of what Listen to Shafter is, then the three directors, each with a portrait beside two short paragraphs. Katie’s text sits to the right of her photo, Melissa’s to the left, Adam’s to the right. On a phone, the photo comes first for each person.

**Keep**

- That sequence.
- The sidewalk photograph of neighbors and children drawing in chalk. It opens the page on its own, full width, with no card on top of it.
- The three portraits: Katie outside the corrugated building, Melissa in the graduation cap, Adam under the tree.
- The facts in each biography: years in town, the Christmas Store and Little Free Library, Citizen of the Year, Grimmway Academy, the Learning Center, Iglesia Compañerismo Cristiano, the Cotton Research Station, Self-Help Enterprises, the farming family, and the degrees.

**Change**

- The Margaret Wheatley quotation comes off. It is a general line about community, it is English only, and it covers the photograph.
- The black band behind the opening paragraph becomes the navy `#1C2331`.
- The opening paragraph is rewritten in plain sentences. The current wording — “comprehensive community benefit organization,” “holistic approach,” “empirical transformation” — does not sound like the rest of the site. The facts stay: founded in 2018, literacy and education, public participation, and programs shaped by conversation with neighbors. The Spanish version is rewritten at the same time.
- The biographies lose the stock praise (“tireless advocate,” “well-respected agent for positive change”) and keep the concrete sentences. Spanish biographies are still empty in the current translation file, so they have to be written before the page is published.

The layout stays fixed. Changing a paragraph or a portrait is a developer edit. Adding another person uses the same row, and that is development work too. This page is not a freeform body, and it is not a program record.

### 8. What happens to the old responses?

The production database and the old fixture file hold real answers, emails, and phone numbers. The fixture file also holds password hashes and must not be copied into this repository.

**Proposal.** The new site starts empty of answers. New answers to the Current Question are read from this site’s readout. Before the old host is shut off, export the old surveys and answers to spreadsheets and store those somewhere private, for the future survey application. Home, about, and the donor page are written again for this site, in place of the old slot-based copy. Resident passwords are not imported. The editor gets a new account.

Old surveys are not browsed from this site.

### 9. Where does the new site run?

The old site is Django on PythonAnywhere, with files on DigitalOcean Spaces and mail through Gmail. Those credentials were in the public repository and need to be rotated regardless of this rebuild.

**Proposal.** Leave the web host undecided until the first version above is accepted. GitHub holds the code. It does not, by that decision, serve the public site. The requirements that matter are ordinary ones: environment variables for secrets, a database you can back up, and a way for the editor to publish a post or a question without editing a server by hand. The web host does not change which tasks the editor has.

## Not in the plan

- A multi-question survey, with access codes and a builder. That is a separate application.
- A program manager. Adding or removing an on-site program takes development work.
- Researcher coding and consensus scoring. That goes with the survey application.
- Copying the old homepage pictures, including Día del Niño and Neighborhood Surveys.
- Taking a card payment on the donor page.
- A general page editor, including editing home, about, or the donor page’s explanation of what a gift supports.
- A screen for inviting or removing an editor.

## First version, once the proposals stand

A resident can open the site in English or Spanish. When a Current Question covers today, that question is the first screen. When it does not, the site opens on the work. A Donate button is in the header on every screen and opens the donor page. A resident can read posts. A donor can see what a gift supports and how to give it.

An editor can sign in and do the three tasks in decision 2, and can update the how-to-give lines, without asking a developer to change a template, a translation file, or a database row.

The survey application, Little Free Library Network, and NeighborLab are separate builds. Each one starts when its steps are written down.

## Where the first build stands

The repository is the first version. Decisions 2, 3, 4, 5, and 8 are in the code as written here. Decision 6 is in the code except the typefaces: Source Serif 4 and Source Sans 3 are stand-ins. The organization logo is the megaphone mark. Each program still has an empty logo box. Decision 9, the web host, is still open. GitHub is still the intended source repository.

- [x] Decision 2 stands. The editor can publish a post, schedule the Current Question, open the readout, and download the spreadsheet.
- [x] Decision 3 stands, including the separate-effort column. Little Free Library tools, NeighborLab, the survey application, and Networks are not in this site.
- [x] Decision 4 stands. The donor page does not charge a card. The editor can change the address, the check note, and the payment link. The page starts with the PayPal link the old site already used.
- [x] Decision 5 stands. Spanish is required before a post, a question, or a how-to-give change is published. A draft can be saved with one language missing.
- [x] Decision 6 stands for color, layout, and the organization logo. Typefaces are still open. Program logos are still empty boxes.
- [x] Decision 8 stands. This site starts with no imported answers and no resident passwords.
- [ ] The Spaces key, database password, mailbox password, and Django secret from the old repository have been rotated, and that repository is private.
- [ ] A web host is chosen. Until then the site runs locally, with SQLite, and uses PostgreSQL when `DATABASE_URL` is set.
