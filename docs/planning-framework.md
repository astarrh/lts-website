# Planning framework

This is the list of decisions to settle before writing the new site. Each one has a proposed answer drawn from the current Listen to Shafter site and from the goal of letting a non-technical person run it. Change any proposal that is wrong. Building starts from the first-version list at the bottom, and from nothing else.

## Already decided

- The new site is a new repository. Bitbucket `astarrh/listen` stays private and is only a reference.
- The old application is not upgraded in place.
- The site is for community residents. Its job is to share the work. Donors have a page of their own.
- A person who does not write code must be able to publish those pages.
- Survey taking is a separate application. It is not part of this site.
- The public site uses one visual system on every page.
- There is no program manager. Shafter Christmas Store and Friends of the Shafter Library have their own websites. Shafter Little Free Library Network and NeighborLab need their own builds, so adding or removing them is development work.
- The theme starts from the current footer blue, `#1C2331`, with a muted gold used only as a small accent.
- A blog is not part of the plan. There is no one to keep it up.

## Decide in this order

Later choices depend on earlier ones. Skip ahead and the first version will grow back into the old site.

### 1. Who is it for right now?

The current site tries to serve residents, staff, newsletter subscribers, donors, blog readers, project followers, and a researcher team that codes written answers by consensus.

**Decided.** Residents first. The site shares the work with them. Donors are the second audience, and they get a page rather than a detour through the resident pages.

A staff editor publishes the pages. Residents and donors do not need accounts.

The researcher role stays out. Coding written answers was its own product, and it leaves with the survey application.

### 2. What must a staff editor do with no help?

The old staff screen offers Surveys, Projects, Networks, Blog, Newsletter, and Question of the Week. Surveys and Blog go somewhere. The other four tiles do nothing. Homepage sentences, donate copy, and signup copy live in numbered slots. Project photos on the homepage are pasted into the template. That is why the theme drifts and why small edits need a developer.

**Proposal.** The editor can do these three things, on a phone-sized screen as well as a laptop:

1. Edit a public page: title, summary, body, one image, and a Spanish version of the text. Save a draft, then publish. A link to another site, such as the Christmas Store, is just a link in that page.
2. Edit the donor page the same way. It says what a gift supports and how to give it. It does not take a payment.
3. Invite another editor, or remove one.

If a task is not on that list, it waits.

### 3. What is the first version?

The old product also has newsletters, a blog, project pages with events, a donate page, a contact log, and the researcher coding desk. The homepage project row is four pictures pasted into the template: Christmas Store, Día del Niño, Neighborhood Surveys, and Little Free Library.

**Proposal.** The first version is a public site that explains the work, plus a donor page.

| In the first version | A separate effort, when its own steps are written down |
| --- | --- |
| Home, about, and ordinary pages | The survey application: writing questions, sharing a link or code, and reading answers |
| A donor page: what a gift supports, and how to give it | Little Free Library Network |
| English and Spanish on those pages | NeighborLab |
| Editor accounts | Newsletter, event registration, a payment flow, a contact database |

Home still explains the work: name community strengths, support local leaders with better information, name hardships, connect people who want to help, and listen to businesses. That copy can be rewritten in the editor.

A blog is not in either column. A screen for adding and removing programs is not in either column. Taking a survey is not in either column of this site.

### 3a. Where the programs live

These programs stay on the list so the first version does not quietly rebuild them.

| Program | What happens |
| --- | --- |
| Shafter Christmas Store | Stays on its own website. This site can mention it with a normal link in a page. |
| Friends of the Shafter Library | Will have its own website. Same as the Christmas Store: a link, when the address exists. |
| Shafter Little Free Library Network | Needs its own feature. That is a separate build, after the steps are written down. |
| NeighborLab | Same as the Little Free Library Network. |

Día del Niño and Neighborhood Surveys are pictures on the current homepage. They are not carried over.

There is no shared program record. Little Free Library Network and NeighborLab do not share a setup, so a manager cannot add or remove them without development work. Building a manager for that would only wrap the same technical job.

### 3b. Where surveys go

The current site is also a survey tool: question types, access codes, a builder, response review, and a homepage question that has stayed up for years. That tool is a product of its own. Putting a smaller copy of it on this site would bring the stale-question problem back, and it would pull the first version away from sharing the work.

**Decided.** This site does not collect answers. Writing questions, opening them for a date range, sharing a link or a code, and reading responses belong to a survey application built later, on its own. The date-range rule still holds there: a question needs a start and an end, and a day with no question shows no question section.

Until that application exists, the public site has no survey block and no “take the survey” button. A later link can point to it once it is real.

### 4. What is the donor page?

Donors are part of the audience, and the way to give should not be a payment form buried in the first version.

**Proposal.** The donor page is an ordinary page with a fixed place in the header. It says what a gift supports and how to give it: an address, a check, or a link to a processor you already use. The editor can change that copy. The page does not charge a card and does not create a donor account.

### 5. How is bilingual copy handled?

The current site mixes Django translations, a Spanish field on some survey text, and a language toggle that does not cover every screen. Some error messages have the languages swapped.

**Proposal.** English and Spanish are both required before a page can be published, including the donor page and the about page. The editor sees the two languages side by side. The public site has one control that switches the whole page. A draft may be saved with one language missing. Publish stays disabled until both are filled in.

**Say if this is wrong.** If some pages are English-only, the rule becomes “Spanish is optional, and the language switch hides anything that has no Spanish text.”

### 6. What should it look like?

The current pages do not share a system. The marketing pages, the survey app, the staff tools, and the email templates were built at different times, with different type, color, and spacing. Several homepage images are embedded in the page itself, including one loaded from a search-result thumbnail.

**Proposal.** The palette is the town’s blue and gold, held back so the pages stay quiet.

The blue is the one already in the footer, `#1C2331`. It is a deep navy, not a bright link blue. It is the header, the footer, the headings, and the buttons. Button text is white.

The gold is `#C4A35A`, a muted shade rather than a bright yellow. It shows up in a few places only: a short rule, the hover on a header link, and the focus outline. It does not fill a section, a button, or a banner. It is also too light to use as paragraph text on a white page, so body text stays navy.

The page background is white. Photography, when a page has any, is a picture you have rights to. The current homepage images are not reused.

One typeface for headings and one for text are still open. So is the logo, if you still use one.

Three page shapes: a reading page, the about page, and the editor. Home and the donor page are reading pages. The editor uses those same shapes, so a published page looks like the draft.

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

The layout stays fixed. An editor can change the paragraphs and replace a portrait. Adding another person uses the same row. This page is not a freeform body, and it is not a program record.

### 8. What happens to the old responses?

The production database and the old fixture file hold real answers, emails, and phone numbers. The fixture file also holds password hashes and must not be copied into this repository.

**Proposal.** The new site starts empty of answers. Before the old host is shut off, export surveys and answers to spreadsheets and store those somewhere private, for the future survey application. Rewrite the public pages in the new editor instead of migrating the old slot-based copy. Resident passwords are not imported. Editors get new accounts.

Past surveys are not browsed from this site’s editor.

### 9. Where does the new site run?

The old site is Django on PythonAnywhere, with files on DigitalOcean Spaces and mail through Gmail. Those credentials were in the public repository and need to be rotated regardless of this rebuild.

**Proposal.** Leave the host undecided until the first version above is accepted. The requirements that matter are ordinary ones: environment variables for secrets, a database you can back up, and a way for you to publish without editing a server by hand. Hosting does not change the pages or the editor.

## Not in the plan

- Survey taking, response review, and the homepage question. Those belong to a separate survey application.
- A blog. Nothing is set up to write it or keep it current.
- A program manager. Adding or removing an on-site program takes development work.
- Researcher coding and consensus scoring. That goes with the survey application.
- Copying the old homepage pictures, including Día del Niño and Neighborhood Surveys.
- Taking a card payment on the donor page.

## First version, once the proposals stand

A resident can open the site in English or Spanish and read the work. A donor can open one page and see what a gift supports and how to give it.

An editor can sign in and do the three tasks in decision 2, without asking a developer to change a template, a translation file, or a database row.

The survey application, Little Free Library Network, and NeighborLab are separate builds. Each one starts when its steps are written down.

## Before the first build

- [ ] Decision 2 stands.
- [ ] Decision 3 stands, including the separate-effort column.
- [ ] Decision 4 stands, or you already have a payment link the donor page should use.
- [ ] Decision 5 stands, or Spanish is explicitly optional.
- [ ] Decision 6 stands, or you have named a different gold.
- [ ] Decision 8 stands.
- [ ] The Spaces key, database password, mailbox password, and Django secret from the old repository have been rotated, and that repository is private.
