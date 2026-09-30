# Planning framework

This is the list of decisions to settle before writing the new site. Each one has a proposed answer drawn from the current Listen to Shafter site and from the goal of letting a non-technical person run it. Change any proposal that is wrong. Building starts from the first-version list at the bottom, and from nothing else.

## Already decided

- The new site is a new repository. Bitbucket `astarrh/listen` stays private and is only a reference.
- The old application is not upgraded in place.
- A person who does not write code must be able to publish pages, build surveys, and read responses.
- The public site uses one visual system on every page.

## Decide in this order

Later choices depend on earlier ones. Skip ahead and the first version will grow back into the old site.

### 1. Who is it for right now?

The current site tries to serve residents, staff, newsletter subscribers, donors, blog readers, project followers, and a researcher team that codes written answers by consensus.

**Proposal.** Two people, for the first version.

- A resident, who can read the site and answer a survey in English or Spanish, with no account.
- A staff editor, who can change the public site and run surveys.

Drop the researcher role unless someone still sits down and codes open-ended answers with the weighted consensus tool. That tool is its own product: competency levels, codes, notes, and a resolution score. It is the hardest process in the old app, and it is separate from “read what people said.”

**Say if this is wrong.** Name anyone else who must do something in the first version, and the one task they cannot do any other way.

### 2. What must a staff editor do with no help?

The old staff screen offers Surveys, Projects, Networks, Blog, Newsletter, and Question of the Week. Surveys and Blog go somewhere. The other four tiles do nothing. Homepage sentences, donate copy, and signup copy live in numbered slots. Project photos on the homepage are pasted into the template. That is why the theme drifts and why small edits need a developer.

**Proposal.** The editor can do these five things, and the test of the first version is that they can do them on a phone-sized screen as well as a laptop:

1. Edit a public page: title, summary, body, one image, and a Spanish version of the text. Save a draft, then publish.
2. Create a survey, add questions, reorder them, write the Spanish text, and set it to open or closed.
3. Copy a link or an access code and send it out.
4. Open a survey and read each response, then download them as a spreadsheet.
5. Invite another editor, or remove one.

If a task is not on that list, it waits.

### 3. What is the first version?

The old product also has a weekly question on the homepage, newsletters, a blog, project pages, event registration, a donate page, a contact log, and the researcher coding desk.

**Proposal.** The first version is the public site plus surveys.

| In the first version | Later |
| --- | --- |
| Home, about, and a handful of ordinary pages | Project pages with events and signups |
| English and Spanish on those pages | A designed email newsletter |
| Create, edit, open, and close a survey | Question of the week on the homepage |
| Question types already in use: short text, long text, yes/no, 1–10, choose one, choose many | Charts and dashboards |
| Public link, plus an optional access code | Accounts for residents |
| Read responses and export a spreadsheet | Coding, tagging, and researcher consensus |
| Editor accounts | Contact database, donate flow, blog |

Home still explains the work: name community strengths, support local leaders with better information, name hardships, connect people who want to help, and listen to businesses. That copy can be rewritten in the editor. It does not need its own special layout.

### 4. How does a resident take a survey?

Today a survey can be open to anyone, locked behind an account, or opened with a short code. Accounts also collect email, phone, and permission to be contacted. The homepage weekly question is a separate, smaller survey.

**Proposal.**

- Answering does not require an account.
- Each survey has a public link.
- A survey can also require a short code before it opens. That covers neighborhood or event surveys without making people register.
- One response is tied to the browser session, so a refresh does not file a second answer. It is not a perfect guard against someone answering twice, and that is acceptable for this work.
- The weekly question is just a survey that staff feature later. It is not a separate system in the first version.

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

**Proposal.** English and Spanish are both required before a page or a survey can be published. The editor sees the two languages side by side. The public site has one control that switches the whole page. A draft may be saved with one language missing. Publish stays disabled until both are filled in.

**Say if this is wrong.** If some pages are English-only, the rule becomes “Spanish is optional, and the language switch hides anything that has no Spanish text.”

### 7. What should it look like?

The current pages do not share a system. The marketing pages, the survey app, the staff tools, and the email templates were built at different times, with different type, color, and spacing. Several homepage images are embedded in the page itself, including one loaded from a search-result thumbnail.

**Proposal.** Decide the look before layout work, with a short brand sheet rather than a redesign of every old page:

- Logo, if you still use one.
- Two colors plus black and white. One color for actions, one for headings.
- One typeface for headings and one for text.
- Real photographs you have rights to, or none. No borrowed images.
- Four page shapes only: a reading page, a list of surveys or updates, a survey being taken, and the editor.

The editor uses those same shapes, so a published page looks like the draft.

**Bring to the next pass.** Any logo file, colors you want kept, and two or three sites whose tone feels right for Listen to Shafter. If you have none, the build uses a plain system and you can restyle it without changing the workflows.

### 8. What happens to the old responses?

The production database and the old fixture file hold real answers, emails, and phone numbers. The fixture file also holds password hashes and must not be copied into this repository.

**Proposal.** The new site starts empty. Before the old host is shut off, export surveys and answers to spreadsheets and store those somewhere private. Rewrite the public pages in the new editor instead of migrating the old slot-based copy. Resident passwords are not imported. Editors get new accounts.

**Say if this is wrong.** If a specific past survey must be browsable inside the new admin, name it. That survey can be imported on purpose. A full historical migration is a separate project.

### 9. Where does the new site run?

The old site is Django on PythonAnywhere, with files on DigitalOcean Spaces and mail through Gmail. Those credentials were in the public repository and need to be rotated regardless of this rebuild.

**Proposal.** Leave the host undecided until the first version above is accepted. The requirements that matter are ordinary ones: environment variables for secrets, a database you can back up, and a way for you to publish without editing a server by hand. Hosting does not change the editor or the survey flow.

## First version, once the proposals stand

A resident can open the site in English or Spanish, read the pages, and submit a survey from a link or a code.

An editor can sign in and do the five tasks in decision 2, without asking a developer to change a template, a translation file, or a database row.

Anything else is a later version, written down when the first one is in use.

## Before the first build

- [ ] Decision 1 stands, or you have named the extra person and their one task.
- [ ] Decision 2 stands.
- [ ] Decision 3 stands, including the “later” column.
- [ ] Decision 4 stands, or you have required resident identity.
- [ ] Decision 5 stands.
- [ ] Decision 6 stands, or Spanish is explicitly optional.
- [ ] Decision 7 has at least a working palette, even a temporary one.
- [ ] Decision 8 stands.
- [ ] The Spaces key, database password, mailbox password, and Django secret from the old repository have been rotated, and that repository is private.
