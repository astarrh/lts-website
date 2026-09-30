# Planning framework

This is the list of decisions to settle before writing the new site. Each one has a proposed answer drawn from the current Listen to Shafter site and from the goal of letting a non-technical person run it. Change any proposal that is wrong. Building starts from the first-version list at the bottom, and from nothing else.

## Already decided

- The new site is a new repository. Bitbucket `astarrh/listen` stays private and is only a reference.
- The old application is not upgraded in place.
- A person who does not write code must be able to publish pages, manage programs, schedule the homepage question, build surveys, and read responses.
- The public site uses one visual system on every page.
- Programs are records an editor can add, edit, reorder, and remove. Shafter Christmas Store and Friends of the Shafter Library link to their own websites. Shafter Little Free Library Network and NeighborLab live on this site.
- The homepage question has a start date and an end date. When no question covers today, that section is not on the page.
- A blog is not part of the plan. There is no one to keep it up.

## Decide in this order

Later choices depend on earlier ones. Skip ahead and the first version will grow back into the old site.

### 1. Who is it for right now?

The current site tries to serve residents, staff, newsletter subscribers, donors, blog readers, project followers, and a researcher team that codes written answers by consensus.

**Proposal.** Two people, for the first version.

- A resident, who can read the site, see current programs, answer the homepage question when one is scheduled, and take a survey, in English or Spanish, with no account.
- A staff editor, who can change the public site, manage programs, and run surveys.

Drop the researcher role unless someone still sits down and codes open-ended answers with the weighted consensus tool. That tool is its own product: competency levels, codes, notes, and a resolution score. It is the hardest process in the old app, and it is separate from “read what people said.”

**Say if this is wrong.** Name anyone else who must do something in the first version, and the one task they cannot do any other way.

### 2. What must a staff editor do with no help?

The old staff screen offers Surveys, Projects, Networks, Blog, Newsletter, and Question of the Week. Surveys and Blog go somewhere. The other four tiles do nothing. Homepage sentences, donate copy, and signup copy live in numbered slots. Project photos on the homepage are pasted into the template. That is why the theme drifts and why small edits need a developer.

**Proposal.** The editor can do these seven things, on a phone-sized screen as well as a laptop:

1. Edit a public page: title, summary, body, one image, and a Spanish version of the text. Save a draft, then publish.
2. Add, edit, reorder, or remove a program. Point it at another website, or at a page on this site.
3. Schedule the homepage question with a start date and an end date.
4. Create a survey, add questions, reorder them, write the Spanish text, and set it to open or closed.
5. Copy a link or an access code and send it out.
6. Open a survey or the homepage question and read each response, then download them as a spreadsheet.
7. Invite another editor, or remove one.

If a task is not on that list, it waits.

### 3. What is the first version?

The old product also has newsletters, a blog, project pages with events, a donate page, a contact log, and the researcher coding desk. The homepage project row is four pictures pasted into the template: Christmas Store, Día del Niño, Neighborhood Surveys, and Little Free Library.

**Proposal.** The first version is the public site, a program list the editor controls, a scheduled homepage question, and surveys.

| In the first version | Later, only if a real workflow shows up |
| --- | --- |
| Home, about, and ordinary pages | Event registration and project signups |
| A program an editor can add or remove | A custom tool for a single program, once that tool is described |
| English and Spanish on those pages | A designed email newsletter |
| Homepage question with a start and end date | Charts and dashboards |
| Create, edit, open, and close a survey | Accounts for residents |
| Question types already in use: short text, long text, yes/no, 1–10, choose one, choose many | Coding, tagging, and researcher consensus |
| Public link, plus an optional access code | Contact database, donate flow |
| Read responses and export a spreadsheet | |
| Editor accounts | |

Home still explains the work: name community strengths, support local leaders with better information, name hardships, connect people who want to help, and listen to businesses. That copy can be rewritten in the editor.

A blog is not in either column.

### 3a. What is a program?

Listen to Shafter has several programs. They should not be baked into the homepage.

| Program | Where it lives |
| --- | --- |
| Shafter Christmas Store | Its own website. This site links to it. |
| Friends of the Shafter Library | Will have its own website. This site links to it once that address exists. |
| Shafter Little Free Library Network | A feature on this site. |
| NeighborLab | A new program. A feature on this site. |

Día del Niño and Neighborhood Surveys are on the current homepage and are not in this list. They come back only if an editor adds them as programs.

**Proposal.** Every program is the same kind of record:

- Name, short description, one image, and Spanish text.
- A place in the order on the public list.
- A destination: an address on another website, or a page on this site.
- Draft or published. Removing it, or returning it to draft, takes it off the public site. The list closes up. No empty card remains.

Christmas Store and Friends of the Shafter Library are the external kind. Little Free Library Network and NeighborLab are the on-site kind. An editor can change that later, or add a fifth program, without a developer.

A program page is a normal page tied to that program. It is not a separate design.

**Still open.** “A feature” for Little Free Library Network and for NeighborLab means more than a page, and that work is not described yet. The first version ships the program record and a page the editor writes. A map, a catalog, a signup, or anything else waits until you describe the steps a resident and an editor actually take. Name those steps before that feature is built. Until then, those two programs are pages.

### 3b. How does the homepage question stay current?

One question has sat on the site for years. A busier site would keep showing it.

**Proposal.** The homepage question is its own item, not a full survey.

- The editor writes the question in English and Spanish and sets a start date and an end date. It cannot be published without both dates.
- The homepage shows the question whose range includes today.
- Two ranges cannot overlap. The editor gets a clear message and the new one is not saved.
- When today falls in no range, the question section is not rendered. The rest of the page moves up. There is no empty box and no “check back later” placeholder.
- Answers are read and exported in the same place as survey answers.

A full survey is unchanged: many questions, a link, an optional code, and its own open and close dates.

### 4. How does a resident take a survey?

Today a survey can be open to anyone, locked behind an account, or opened with a short code. Accounts also collect email, phone, and permission to be contacted. The homepage weekly question is a separate, smaller survey.

**Proposal.**

- Answering does not require an account.
- Each survey has a public link.
- A survey can also require a short code before it opens. That covers neighborhood or event surveys without making people register.
- One response is tied to the browser session, so a refresh does not file a second answer. It is not a perfect guard against someone answering twice, and that is acceptable for this work.
- The homepage question follows the date rules in decision 3b. It is not a survey pinned to the homepage.

**Say if this is wrong.** If you need to know the name of every respondent, or to stop a second response from the same person, the first version needs resident accounts and the scope changes.

### 5. What does “review responses” mean?

The old review screens mix three jobs: read answers, see counts, and code written answers into categories until reviewers agree.

**Proposal.** Review means read and export.

- Staff open one survey and see one row per respondent, with each answer in a column.
- They can search the written answers.
- They can download a spreadsheet.
- Counts for yes/no, ratings, and choices are simple totals on that same screen.

Theme coding, quotes pulled for a report, and charts wait until the read-and-export screen has been used on a real survey.

### 6. How is bilingual copy handled?

The current site mixes Django translations, a Spanish field on some survey text, and a language toggle that does not cover every screen. Some error messages have the languages swapped.

**Proposal.** English and Spanish are both required before a page, a program, a homepage question, or a survey can be published. The editor sees the two languages side by side. The public site has one control that switches the whole page. A draft may be saved with one language missing. Publish stays disabled until both are filled in.

**Say if this is wrong.** If some pages are English-only, the rule becomes “Spanish is optional, and the language switch hides anything that has no Spanish text.”

### 7. What should it look like?

The current pages do not share a system. The marketing pages, the survey app, the staff tools, and the email templates were built at different times, with different type, color, and spacing. Several homepage images are embedded in the page itself, including one loaded from a search-result thumbnail.

**Proposal.** Decide the look before layout work, with a short brand sheet rather than a redesign of every old page:

- Logo, if you still use one.
- Two colors plus black and white. One color for actions, one for headings.
- One typeface for headings and one for text.
- Real photographs you have rights to, or none. No borrowed images.
- Four page shapes only: a reading page, a list (programs or surveys), a question being answered, and the editor. The homepage is a reading page with two optional regions, programs and the question. Either region can be absent.

The editor uses those same shapes, so a published page looks like the draft.

**Bring to the next pass.** Any logo file, colors you want kept, and two or three sites whose tone feels right for Listen to Shafter. If you have none, the build uses a plain system and you can restyle it without changing the workflows.

### 8. What happens to the old responses?

The production database and the old fixture file hold real answers, emails, and phone numbers. The fixture file also holds password hashes and must not be copied into this repository.

**Proposal.** The new site starts empty. Before the old host is shut off, export surveys and answers to spreadsheets and store those somewhere private. Rewrite the public pages in the new editor instead of migrating the old slot-based copy. Resident passwords are not imported. Editors get new accounts.

**Say if this is wrong.** If a specific past survey must be browsable inside the new admin, name it. That survey can be imported on purpose. A full historical migration is a separate project.

### 9. Where does the new site run?

The old site is Django on PythonAnywhere, with files on DigitalOcean Spaces and mail through Gmail. Those credentials were in the public repository and need to be rotated regardless of this rebuild.

**Proposal.** Leave the host undecided until the first version above is accepted. The requirements that matter are ordinary ones: environment variables for secrets, a database you can back up, and a way for you to publish without editing a server by hand. Hosting does not change the editor or the survey flow.

## Not in the plan

- A blog. Nothing is set up to write it or keep it current.
- Researcher coding and consensus scoring, unless you say that work still happens.
- Copying the old homepage pictures, including Día del Niño and Neighborhood Surveys, unless an editor adds them back as programs.

## First version, once the proposals stand

A resident can open the site in English or Spanish, read the pages, see the programs an editor has published, answer the homepage question when one is scheduled, and submit a survey from a link or a code. On a day with no scheduled question, the page simply has no question section.

An editor can sign in and do the seven tasks in decision 2, without asking a developer to change a template, a translation file, or a database row.

A custom Little Free Library or NeighborLab tool is a later version, and it starts only after the steps for that program are written down.

## Before the first build

- [ ] Decision 1 stands, or you have named the extra person and their one task.
- [ ] Decision 2 stands.
- [ ] Decision 3 stands, including the “later” column.
- [ ] The program list in decision 3a is complete.
- [ ] Decision 4 stands, or you have required resident identity.
- [ ] Decision 5 stands.
- [ ] Decision 6 stands, or Spanish is explicitly optional.
- [ ] Decision 7 has at least a working palette, even a temporary one.
- [ ] Decision 8 stands.
- [ ] The Spaces key, database password, mailbox password, and Django secret from the old repository have been rotated, and that repository is private.
