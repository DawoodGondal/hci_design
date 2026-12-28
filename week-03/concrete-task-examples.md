# Week 3 — Development of Concrete Task Examples

**Student:** Muhammad Dawood  
**System:** Campus Library Book Search & Reservation System  
**Deliverable:** Three concrete task examples with step-by-step user expectation matrices

## Scope and relationship to Week 2

These examples turn the [Week 2 task analysis](../week-02/task-analysis-report.md) into specific situations that can guide interface design and later usability walkthroughs. Names, book records, reference numbers, and locations below are fictional test data. Frequencies are assumed patterns, not measured usage. Campus policies and available features require validation with the library.

Each scenario states a user need without prescribing button positions or screen layouts. Each matrix then describes a proposed interaction sequence, expected feedback, and recovery behavior. These expectations are design requirements to test, not observations of an existing implementation.

| ID | Category | Concrete user goal | Distinct outcome |
| --- | --- | --- | --- |
| T1 | Core routine | Reserve an available coursework book at Central Library | One confirmed pickup reservation |
| T2 | Rare/occasional | Join a hold queue for a required edition when all copies are on loan | One recorded queue entry, with no guaranteed pickup date |
| T3 | Administrative/setup | Change the default pickup location after moving campus | A saved preference used by a new reservation draft |

## T1. Core routine task — reserve an available book

### Concrete scenario

Ali, a second-year computing student, regularly uses the library for coursework. After class, he uses his phone to find the physical second edition of the fictional book *Foundations of Interface Design* by Sara Khan. He wants to collect it at Central Library before his next study session. He knows the title and author but not the catalogue identifier. In the prepared test catalogue, one eligible copy is available at Central Library.

**Assumed frequency:** a recurring task during teaching weeks.

**Initial state:** Ali is on the catalogue homepage and signed out. The search is blank. His account is active and within borrowing limits. No reservation for this title exists on his account. The catalogue contains both first and second editions, making edition checking necessary.

**Prerequisites:** internet access, basic search skills, campus credentials and any required second factor. Central Library supports pickup for the selected copy. Availability must still be rechecked at submission.

**User goal:** obtain a confirmed reservation for the correct physical edition at Central Library.

### Step-by-step user expectation matrix

| Step / HTA reference | User action | What the user expects to understand | Expected system response | Exception or recovery |
| --- | --- | --- | --- | --- |
| 1 / 1.1–1.3, 2.1 | Search for the title and author. | The query will search the catalogue; an identifier is optional. | Show matching records, result count, and the submitted query. | For no results, offer query revision and removable filters. |
| 2 / 2.2–2.3 | Compare results and narrow to physical books if needed. | Similar titles and editions can be distinguished. | Display author, edition, format, and useful availability summaries. | Let Ali change/remove filters without losing the query. |
| 3 / 3.1–3.3 | Open the second edition and choose the Central Library copy. | This is the requested edition and its pickup option is supported. | Show the book details and current reservation eligibility. | If the copy is unavailable, offer alternatives; do not silently substitute an edition. |
| 4 / 4.1–4.3 | Sign in and review the retained selection. | Authentication will preserve the book and check his borrowing privileges. | Return to the selected book and show eligibility or a specific restriction. | Allow authentication retry; explain restrictions before proceeding. |
| 5 / 5.1–5.2 | Confirm Central Library and review the request. | The selected book, edition, and pickup site are correct. | Present a review summary and applicable collection conditions. | Allow correction or cancellation before submission. |
| 6 / 5.3 | Submit once. | A definite recorded outcome will follow. | Recheck availability/eligibility, prevent duplicate submission, and report the result. | If availability changes, explain it. If the response is uncertain, direct Ali to history before retrying. |
| 7 / 6.1–6.3 | Check confirmation and reservation history. | The request exists, and confirmed does not automatically mean ready for pickup. | Show a reference, correct book/location, status, and collection instructions. | If pending or rejected, identify that status and the next action explicitly. |

### Success criteria and final state

- Exactly one confirmed reservation is recorded for Ali, the second physical edition, and Central Library.
- Confirmation and reservation history agree on the reference, book, location, and status.
- Ali can explain the next collection step and identify any library-supplied deadline.
- No different edition is substituted without his agreement; no duplicate request is created.

**Expected final state:** a confirmed reservation is visible in history; collection remains a later activity. A search result, submission click, pending request, or queue entry alone does not satisfy this task.

## T2. Rare/occasional task — request an unavailable edition through a hold queue

### Concrete scenario

Mariam usually borrows available books directly. During exam preparation, she needs the fictional third edition of *Applied Database Practice* by Imran Saleem because her instructor's exercises use that edition. The second edition is available, but all physical copies of the required third edition are on loan. She wants to join its hold queue at Central Library, while understanding that it may not arrive before her exam.

**Assumed frequency:** occasional, during high-demand periods or when a particular edition is unavailable.

**Initial state:** Mariam is signed in on a laptop and viewing the required edition's details. Every eligible copy is on loan. She has no existing queue entry for this edition and no account restriction. The proposed system offers a hold queue.

**Prerequisites:** a library policy permitting holds on this edition; an eligible account; basic understanding of status messages. Queue length, loan returns, and collection timing must not be invented or guaranteed.

**User goal:** obtain one recorded hold-queue entry for the exact edition at a supported pickup location, with an accurate understanding of its status.

### Step-by-step user expectation matrix

| Step / HTA relationship | User action | What the user expects to understand | Expected system response | Exception or recovery |
| --- | --- | --- | --- | --- |
| 1 / 3.1 | Verify author, third edition, and physical format. | The request will target the edition required for her exercises. | Clearly identify the selected record and distinguish other editions. | Offer comparison without substituting a different edition automatically. |
| 2 / 3.2 | Inspect availability and request options. | All copies are on loan; a hold is different from immediate reservation. | Show unavailable status and explain the optional queue route. | If holds are unsupported, explain the limitation and offer an alternative/help route. |
| 3 / recovery branch of Plan 3 | Choose to join the hold queue. | Joining requires an explicit decision and has no guaranteed collection date. | Explain queue conditions and any known status information; check for an existing entry. | If already queued, show the existing request rather than creating another. |
| 4 / extension of 4.3 and 5.1–5.2 | Confirm eligibility, pickup location, and the exact edition. | Her account and location support this request. | Present a hold review with book, edition, location, and relevant policy information. | Explain restrictions or unsupported pickup options and allow cancellation. |
| 5 / extension of 5.3 | Confirm the hold once. | One queue entry will be recorded after validation. | Validate conditions and return a definite outcome. | On an uncertain response, offer history/status checking before retry. |
| 6 / extension of 6.1–6.3 | Check the hold in account history. | The request is queued, not pickup-ready or a guaranteed exam-time delivery. | Show its reference, edition, location, queued status, and how to follow updates. | Show queue position only if supported and reliable; do not fabricate an estimated date. |

### Success criteria and final state

- Exactly one active queue entry exists for Mariam and the required third edition.
- The recorded pickup location and request reference are visible in history.
- Mariam identifies the outcome as queued and understands that pickup availability is not guaranteed before her exam.
- If a queue cannot be joined, the system records no false success and explains a next step. This is a supported unsuccessful exit, not goal completion.

**Expected final state:** a queued hold exists, with guidance on checking updates. This scenario expands Week 2's optional hold-queue recovery branch; it does not claim to achieve Week 2 Goal 0's confirmed pickup reservation.

## T3. Administrative/setup task — change the default pickup location

### Concrete scenario

Usman has moved from Central Campus to Science Campus for the new semester. He uses the library portal on his laptop and wants future book requests to default to Science Campus Library. He already has reservation R-104 at Central Library and does not intend to change that existing request.

**Assumed frequency:** infrequent profile setup, such as after a campus move.

**Initial state:** Usman is signed in. His saved default pickup location is Central Library. R-104 remains at Central Library. Both sites are supported for his account. A test book with a copy eligible for Science Campus pickup is available for a later draft check.

**Prerequisites:** profile access, ability to select a preference and save it, and a proposed preference feature. This setup function extends Week 2's reservation scope. Proposed policy: changing the default affects new drafts only; existing requests require a separate explicit change if that feature is supported.

**User goal:** save Science Campus Library as the future default and verify its use without changing R-104 or accidentally reserving another book.

### Step-by-step user expectation matrix

| Step | User action | What the user expects to understand | Expected system response | Exception or recovery |
| --- | --- | --- | --- | --- |
| 1 | Open library profile/preferences. | Pickup preferences can be reviewed under his own account. | Show the currently saved default as Central Library. | If signed out or expired, authenticate and return to preferences. |
| 2 | Inspect available pickup locations. | Only locations supported for his account can be selected. | Show readable location names and any applicable limitations. | If Science Campus is unsupported, explain why and retain the current preference. |
| 3 | Select Science Campus Library. | This is an unsaved change until confirmed. | Indicate the new selection and explain that existing reservations remain unchanged. | Allow cancellation to restore the previous saved value. |
| 4 | Save the preference. | A success message means the new value was persisted. | Validate the location, save it, and report success or a specific failure. | On failure, preserve the choice for retry; do not claim it was saved. |
| 5 | Reopen preferences after leaving the page. | The new default persists beyond the editing screen. | Display Science Campus Library as the saved default. | If the old value appears, treat the task as incomplete and provide retry/support. |
| 6 | Start a fresh reservation draft for the eligible test book. | The supported new default will be preselected and still reviewable. | Preselect Science Campus Library; allow review and an override where permitted. | If a book cannot use that site, explain the constraint and request an explicit choice. |
| 7 | Leave the draft without submitting; check R-104. | Testing the preference creates no request and changes no existing reservation. | Keep R-104 at Central Library; create no new confirmed request. | Any unexpected existing-request change or unintended reservation is a failure. |

### Success criteria and final state

- Reopened preferences show Science Campus Library as the persisted default.
- A fresh eligible-book draft preselects that location and allows its review.
- Existing reservation R-104 remains assigned to Central Library.
- The verification exercise creates no new confirmed reservation.

**Expected final state:** the profile has a new default; the existing reservation is unchanged and the verification draft is abandoned. This is configuration success, not book-reservation success.

## Cross-task design implications and evaluation use

The interface must distinguish reservation confirmation, queue entry, pickup readiness, and preference saving. Preserve relevant context through login and failure recovery. Give feedback that can be checked later in history or reopened preferences, rather than relying solely on a temporary message.

For later testing, give participants each scenario's need and initial conditions without the matrix, so the proposed sequence does not coach their behavior. The evaluator can use the matrix to compare actions and feedback with expectations. Record completion, assistance, wrong turns, duplicates, and whether users understand the final state. No timings or completion rates have been measured for this exercise.

## Deliverable checklist

- Three distinct examples: routine reservation, occasional hold, and profile setup.
- Each includes a concrete context, initial state, prerequisites, user goal, and final state.
- Each includes a step-by-step matrix of user action, expectation, system response, and recovery.
- Success criteria are observable and distinguish successful completion from an unsuccessful exit.
- Week 2 links and scope extensions are stated; fictional data and assumptions are explicit.
