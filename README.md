<p align="center">
  <a href="https://asktrace.app"><img src="images/preview.png" alt="Trace: everything you need, in one place" width="820"></a>
</p>

<h1 align="center">Trace</h1>

<p align="center">
  Notes, past board questions, NCERT, Exemplar, tests and an AI tutor<br>
  for CBSE Class 11 and 12, in one place.
</p>

<p align="center">
  <a href="https://asktrace.app"><b>Open Trace</b></a> ·
  <a href="CHANGELOG.md"><b>Changelog</b></a> ·
  <a href="https://asktrace.app/privacy">Privacy</a> ·
  <a href="mailto:aditya@asktrace.app">Contact</a>
</p>

---

> **This repository is the public page for Trace.** The app's code and study content are in a private repository. Here you can see what Trace does and follow everything that changes.

## What it is

Studying for boards usually means a textbook, a notes PDF, a folder of old papers, a marking scheme and a chatbot that has no idea what page you are on. Trace puts them on one screen.

You open a chapter and read the notes. The board questions on that topic sit beside them. If you get stuck, the AI tutor already knows which section you are reading.

![Trace on a laptop](images/home.png)

## In numbers

| | |
|---|---|
| **Subjects** | Physics, Chemistry, Maths, English |
| **Chapters** | 104 across Class 11 and 12 |
| **Questions** | 13,823 |
| **Past board questions** | 5,537 from the 2022 to 2026 papers (Class 12) |
| **NCERT questions** | 3,974 |
| **Exemplar questions** | 4,312 |
| **Built in** | 667 commits, since 5 November 2026 |

<sub>Counted on 27 December 2026.</sub>

## What you can do

### Read
- Notes for every chapter, built on NCERT and organised by topic
- Diagrams beside the formulas they explain, and reactions and structures drawn properly
- Highlight, mark a doubt, and add your own notes
- Pick up where you left off, on any device

### Practise
- Past board questions sorted by topic, with CBSE's marking scheme
- How often each topic has been asked, so you know what to study first
- NCERT and Exemplar questions with answers
- Timed board-pattern papers, chapter tests and MCQ drills for Class 12

![Past questions, NCERT and Exemplar](images/questions.png)

### Ask
- A tutor that sees the section you are reading, so "what is n here?" just works
- Ask by typing, speaking or sending a photo
- Ask about any single question from its card

![The tutor knows which page you are on](images/tutor.png)

### Teach (Beta)
- Teachers can make a class, set work from real board questions and mark it

## On your phone

Trace runs in the browser and can be installed as an app.

<p align="center"><img src="images/phone.png" alt="Trace on a phone" width="300"></p>

## How it is built

| Part | Built with |
|---|---|
| App | Next.js, React, TypeScript |
| Hosting | Cloudflare Workers |
| Data | PostgreSQL, with vector search for the tutor |
| Maths and chemistry | KaTeX for formulas, SmilesDrawer for structures |
| Past papers | A custom Python tool that turns whole CBSE papers into single question cards |

One of the hardest parts was the past papers. They come as PDFs with two languages, scanned pages, tables, diagrams, QR codes and either/or questions, and no two years look the same. The goal was one clean card per question, matched to its marking scheme. You can follow it in the [changelog](CHANGELOG.md), mostly from 10 to 17 November.

## Try it

Two full chapters in every subject are free at **[asktrace.app](https://asktrace.app)**.

## Contact

Built by [Aditya Pokuri](https://github.com/adityapokuri229). Feedback and ideas: [aditya@asktrace.app](mailto:aditya@asktrace.app)

<sub>Trace is an independent project. It is not affiliated with or endorsed by CBSE or NCERT.</sub>
