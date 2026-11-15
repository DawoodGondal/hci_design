# HCI Design Repository

## Week 1: Introduction to HCI & User Experience Workflow

Initial review and deliverables completed on **15 November 2026**.

| Requirement | Initial evidence | Current result |
| --- | --- | --- |
| Understand the HCI design life cycle | No notes in repository | [Workflow notes](week-01/hci-workflow.md) prepared; student reading/reflection remains a learning activity |
| Install/register for Figma or Balsamiq | Existing signed-in Figma account and Free team found | Figma web environment verified; no desktop installation needed |
| Explore the design canvas | Existing tutorial files found; prior exploration not verifiable | New file created, renamed, SVG imported as editable layers, dimensions inspected, zoom-to-fit used |
| Identify everyday app/website usability flaws | No evaluation report | [Wikipedia portal review](week-01/evaluation-report.md), three findings with reproduction steps and screenshots |
| Create an initial GitHub design repository | Local Git and origin configured; remote had no refs | This repository now contains notes, evaluation evidence, and initial wireframes |

### Deliverables

- [Figma design file](https://www.figma.com/design/W9d1uLoO7iVYrnRA6pfp8v/Week-1---HCI-Wikipedia-Usability-and-Wireframes) (uses existing account/team permissions).
- [Editable SVG wireframes](week-01/wireframes/wikipedia-redesign.svg): home and language picker concepts.
- [Tool setup and canvas log](week-01/tool-setup.md).
- [Evaluation report](week-01/evaluation-report.md) and [planned user test](week-01/test-plan.md).
- [HCI life cycle notes](week-01/hci-workflow.md).

Open the SVG directly in a browser or import it into Figma. Rebuild it with `python week-01/build_wireframes.py` (Python standard library only). The screens are static low-fidelity concepts, not a working search application. User testing has not been conducted.

The pre-existing empty `python.py` is retained untouched and is not a Week 1 deliverable.
