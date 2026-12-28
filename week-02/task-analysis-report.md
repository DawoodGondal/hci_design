# Week 2 — Task-Centered Process and Task Analysis

**Student:** Muhammad Dawood  
**Target system:** Campus Library Book Search & Reservation System  
**Deliverables:** Hierarchical Task Analysis (HTA) diagram and report

## 1. Scope and method

This exercise models a proposed campus library service. It is a task-centered analysis based on an explicit student scenario, rather than an observation of an implemented campus portal. No interviews, institutional policies, or participant results were supplied. Validate the assumptions below with students and library staff before implementation.

The analysis describes what the user needs to accomplish. It avoids prescribing screen coordinates or a particular UI. Task numbers match the [HTA diagram](hta-diagram.svg) and [editable Mermaid source](hta-diagram.mmd).

## 2. User, context, and goal

**Primary user:** an enrolled student seeking a physical book for coursework.

**Scenario:** A student knows a topic, title, or author, searches the campus catalogue, identifies a suitable edition, and requests an available copy at a supported pickup location. The student needs a clear outcome and collection instructions.

**Goal 0:** Find a suitable book and obtain a confirmed reservation for pickup.

Success means the system records a reservation and presents its reference, status, pickup location, and collection instructions. A button click alone is not confirmation. Physical collection, returns, fine payment, staff processing, and e-book access are outside this HTA.

## 3. User assumptions and technical prerequisites

| ID | Assumption to validate | Design implication |
| --- | --- | --- |
| A1 | Students can search without signing in; reserving requires campus authentication. | Delay login until needed and retain the selected book. |
| A2 | A student can begin with a topic, title, author, or identifier. | Support partial information and query revision. |
| A3 | Students may confuse editions or books with similar titles. | Expose author, edition, format, and location before reservation. |
| A4 | Catalogue and eligibility information may change during the task. | Recheck conditions when submitting; communicate changes. |
| A5 | The user may use a phone, keyboard, or assistive technology. | Provide readable structure, labelled controls, and accessible feedback. |

Required technical skills: open a browser and follow a link; type and revise a search; select a result; use basic filters; sign in with campus credentials and any required second factor; read reservation status and pickup instructions. Specialist library classification knowledge, advanced search syntax, programming, and knowledge of an ISBN are not prerequisites. New students may need brief guidance on editions and pickup terminology.

Required resources: network access, a supported device/browser, and a campus account with borrowing privileges for reservation. Credentials and any second-factor device must be available at authentication time. Reading and language support needs should be researched rather than assumed away.

## 4. Proposed system and policy assumptions

| ID | Proposed behavior — not verified campus policy |
| --- | --- |
| P1 | Physical copies eligible for reservation can be requested for pickup. Catalogue availability is indicative until submission is checked. |
| P2 | If all reservable copies are unavailable, the system may offer a hold queue. Queue entry requires separate consent and has no guaranteed pickup date. |
| P3 | Account restrictions, borrowing limits, or existing reservations can prevent a new request. The system explains the applicable reason and next step. |
| P4 | Only supported pickup locations are offered. If exactly one is supported, the user confirms it rather than selecting from a list. |
| P5 | A confirmed request provides a reference and status. Collection deadlines follow local policy; no duration is invented here. |
| P6 | A session timeout or uncertain submission must allow status checking before retrying, to avoid duplicate requests. |

## 5. Hierarchical Task Analysis

### 0. Find a suitable book and reserve it

**Plan 0:** Perform 1 → 2 → 3 → 4 → 5 → 6. Skip credential entry in 4.1 if already authenticated, but still check eligibility in 4.3. Repeat 2–3 when no suitable book is found. If reservation is unavailable, use the recovery decision below. Stop at a confirmed outcome or an explicit unsuccessful exit.

### 1. Establish the search need

- **1.1** Identify a topic, title, author, or identifier.
- **1.2** Decide necessary edition, format, and campus constraints.
- **1.3** Open the campus library catalogue.

**Plan 1:** Do 1.1, optionally refine requirements in 1.2, then do 1.3.

### 2. Search and refine results

- **2.1** Enter a query and submit the search.
- **2.2** Review the result list and result count.
- **2.3** Revise the query or apply/remove filters when needed.

**Plan 2:** Do 2.1 → 2.2. If results are empty, too broad, or unsuitable, do 2.3 and repeat 2.1–2.2 as appropriate. A filter change may refresh results directly. Continue when a plausible candidate exists; exit or request help if repeated revision fails.

### 3. Assess a candidate book

- **3.1** Open a candidate and compare title, author, edition, and format with the need.
- **3.2** Inspect copy availability, location, and reservation options.
- **3.3** Choose a suitable reservable copy, or decide how to proceed.

**Plan 3:** Do 3.1 → 3.2 → 3.3. If unsuitable, inspect another candidate or return to 2. If a suitable reservable copy exists, proceed to 4. If none exists, choose a different edition/book, explicitly join a hold queue if offered, or exit. A hold-queue entry is a separate outcome, not a confirmed pickup reservation.

### 4. Establish reservation eligibility

- **4.1** Sign in with campus credentials if required.
- **4.2** Return to and verify the retained book/copy selection.
- **4.3** Check borrowing eligibility and any displayed restriction.

**Plan 4:** Do 4.1 only if needed, then 4.2 → 4.3. Retry authentication after correcting an error, or use account support. If selection is lost, return to 3. If ineligible, follow the stated resolution route or exit; do not continue to submission.

### 5. Review and submit the request

- **5.1** Select or confirm a supported pickup location.
- **5.2** Review the book, edition, pickup details, and displayed conditions.
- **5.3** Submit once and wait for a definite response.

**Plan 5:** Do 5.1 → 5.2 → 5.3. Correct details before submission, or cancel. If availability or eligibility changed, review the explanation and return to 3 or 4. If the result is uncertain, go to 6.1 to check status before submitting again.

### 6. Verify and retain the outcome

- **6.1** Inspect confirmation or reservation history to determine the recorded status.
- **6.2** Verify the reservation reference, book, and pickup location.
- **6.3** Retain the collection instructions and note any deadline supplied by the library.

**Plan 6:** Do 6.1 first. If a confirmed reservation exists, do 6.2 → 6.3 and finish. If a request is pending, follow its status guidance without treating it as pickup-ready. If definitely rejected, recover at 3–5 according to the reason. If status remains unknown, use support rather than repeatedly submitting.

## 6. Exceptions and task outcomes

| Trigger | User response | Outcome / next task |
| --- | --- | --- |
| No search results | Simplify query, remove filters, try author/topic | Repeat 2, or exit with help route |
| Wrong edition or format | Compare another result | Repeat 3 or return to 2 |
| All copies unavailable | Consider an alternative or consent to an offered queue | Return to 2/3, queue outcome, or exit |
| Sign-in failure or timeout | Correct credentials, reauthenticate, verify retained selection | Repeat 4; check 6.1 if a submission may have occurred |
| Borrowing restriction | Read reason and follow library support route | Stop reservation flow until resolved |
| Copy becomes unavailable on submit | Review updated choices | Return to 3; no success claim |
| Network failure after submission | Inspect reservation history/status first | Continue 6 or contact support; retry only after definite failure |
| Confirmed reservation | Retain reference and instructions | Goal achieved; collection occurs later |

## 7. Design implications and validation

Preserve the query and book selection across authentication. Make filters removable and empty-result recovery clear. Distinguish available, requested, confirmed, queued, and ready-for-pickup states. Validate availability and eligibility when submitting, while preventing duplicate requests. Present confirmation in an accessible status region and provide a persistent reservation-history route.

Validate the hierarchy through a student walkthrough and a library-staff policy review. Ask students to find a specified edition, recover from no results, reserve an eligible copy, and handle an unavailable copy or uncertain submission. Record task completion, wrong turns, assistance, and whether users identify the final status correctly. These are planned activities; no results have been collected.

## 8. Conclusion

The core goal decomposes into six main tasks, each with three user actions. Plans define order, conditions, loops, and exits. The HTA makes search recovery, eligibility, availability changes, and confirmation explicit so that later wireframes can support the full task rather than only its ideal path.
