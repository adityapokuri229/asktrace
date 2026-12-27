<p align="center">
  <a href="https://asktrace.app"><img src="images/banner.svg" alt="Trace. Everything you need, in one place. Notes, PYQs, NCERT, Exemplar, tests and an AI tutor for CBSE Class 11 and 12." width="100%"></a>
</p>

<p align="center">
  <a href="CHANGELOG.md"><img src="images/changelog.svg" alt="Changelog" height="46"></a>
  &nbsp;
  <a href="https://asktrace.app"><img src="images/try-free.svg" alt="Try Free" height="46"></a>
</p>

<br>

**Studying for boards usually takes five tabs:** a textbook, a notes PDF, old papers, a marking scheme, and a chatbot that has no idea what page you're on.

**Trace is one.** Read the chapter with its board questions right beside it. Stuck? Ask. The tutor can already see your page.

<p align="center">
  <a href="https://asktrace.app"><img src="images/demo.gif" alt="Trace in use: reading Electrochemistry, jumping to the Nernst equation, asking the tutor what n is, and opening the answer to a board question" width="100%"></a>
</p>

<p align="center"><sub>The real app, open on Electrochemistry. <a href="https://asktrace.app">Try it yourself on the home page</a>, no account needed.</sub></p>

<br>

<img src="images/numbers.svg" alt="13,823 questions, 5,537 past board questions, 104 chapters, 4 subjects" width="100%">

<br>

## Ask "what is n here?" and get the right n

Physics and Chemistry use the same letters for different things. Trace's tutor reads the section you have open, so it answers for *your* page. Type, talk or send a photo.

<img src="images/tutor.png" alt="The same question answered from the page the student has open" width="100%">

<br>

## See what the board really asks

Five years of board questions, 2022 to 2026, sorted by topic, with CBSE's marking scheme and a worked answer. Repeats are merged, so you can see how often each one came back. NCERT and Exemplar questions sit in the same place.

<img src="images/questions.png" alt="Board questions on refraction by a lens, by year, with filters for topic, marks and type" width="100%">

<br>

## Notes that fit the subject

Maths exercises are split into question types. Physics diagrams sit next to their formulas. Chemistry shows what each test proves. English covers themes and poetic devices.

<img src="images/notes.png" alt="Maths notes for Integrals, Exercise 7.2, split into question types" width="100%">

<br>

## And the rest

| | |
|:--|:--|
| **Timed tests** | Board-pattern papers, chapter tests and MCQ drills for Class 12 |
| **Your own marks** | Highlight, flag a doubt, add a note, save a question |
| **Any device** | Works on phone, tablet and laptop, installs like an app, and opens where you stopped |
| **For teachers** | Make a class, set work from real board questions and mark it (Beta) |

<br>

## Built in 53 days

<a href="CHANGELOG.md"><img src="images/timeline.svg" alt="671 commits in 53 days, from 5 November to 27 December 2026" width="100%"></a>

Every day with a commit is written up in the **[changelog](CHANGELOG.md)**.

<details>
<summary><b>The hard part: turning CBSE papers into question cards</b></summary>
<br>

CBSE papers are PDFs made for printing. Many are scans. Hindi and English share a file, tables and diagrams run across pages, QR codes land on top of text, and "either/or" questions hide two questions under one number.

Trace has its own tool for this. It finds where each question starts and ends, cuts it out exactly as printed, separates the choices, pairs it with its marking scheme and tags its chapter. Every past answer is then compared with CBSE's scheme.
</details>

<details>
<summary><b>What it's made with</b></summary>
<br>

| | |
|:--|:--|
| **App** | Next.js, React, TypeScript |
| **Hosting** | Cloudflare Workers |
| **Data** | PostgreSQL, with vector search for the tutor |
| **Formulas and structures** | KaTeX, SmilesDrawer |
| **Paper processing** | Python, PyMuPDF, Tesseract |
| **Payments** | Cashfree |

The app's code and study content are in a private repository. This one is Trace's public page, plus the tools in [public-utils](public-utils).
</details>

<br>

## Use our tools in your own project

All of Trace's public components are in **[public-utils](public-utils)**, free to use: a chemistry and formula display, an architecture map, a live notification hub and an exam paper cutter.

<br>

## Start with two free chapters in every subject

After that it's **₹49 for a month**, or **₹169 until your boards**, for one class.

<p align="center">
  <br>
  <a href="https://asktrace.app"><img src="images/try-free.svg" alt="Try Free" height="46"></a>
</p>

<p align="center">
  Made by <a href="https://github.com/adityapokuri229">Aditya Pokuri</a> · <a href="mailto:aditya@asktrace.app">aditya@asktrace.app</a><br>
  <sub>Trace is independent, and is not affiliated with or endorsed by CBSE or NCERT.</sub>
</p>
