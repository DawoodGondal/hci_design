# Week 2 — Task-Centered Process & Task Analysis

**Exercise:** Campus Library Book Search & Reservation System

- [Task analysis report](task-analysis-report.md): user goals, assumptions, prerequisite skills, numbered hierarchy, plans, and recovery paths.
- [HTA diagram](hta-diagram.svg): view in a browser or download for submission.
- [Mermaid diagram source](hta-diagram.mmd): editable hierarchy.
- [Diagram generator](build_diagram.py): regenerate the SVG with Python's standard library.

The report and diagram use matching task IDs. This is an analytical model of a proposed system; campus policy assumptions and user behavior still require validation. No user-study results are claimed.

## Quick explanation for class

An HTA breaks a user's goal into tasks and smaller actions. Its plans explain when and in what order tasks occur, including repetition and alternatives. This model's six main tasks are: establish the search need, search, assess a book, establish eligibility, submit, and verify the outcome.

Example: after a search gives no suitable results, the student changes the query or filters and repeats the search. After an uncertain reservation submission, the student checks history before retrying to avoid duplicates.
