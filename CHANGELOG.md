<p align="center">
  <img src="images/changelog-banner.svg" alt="Trace changelog. 668 commits, every one listed." width="100%">
</p>

Every change to **[Trace](https://asktrace.app)**, newest first. Each line is one commit from the private code repository, with its ID on the left.

<p>
  <img src="images/tag-added.svg" alt="Added" height="24" align="top">&nbsp;87&nbsp;&nbsp;&nbsp;
  <img src="images/tag-payments.svg" alt="Plans and payments" height="24" align="top">&nbsp;91&nbsp;&nbsp;&nbsp;
  <img src="images/tag-improved.svg" alt="Improved" height="24" align="top">&nbsp;177&nbsp;&nbsp;&nbsp;
  <img src="images/tag-fixed.svg" alt="Fixed" height="24" align="top">&nbsp;104&nbsp;&nbsp;&nbsp;
  <img src="images/tag-engineering.svg" alt="Engineering" height="24" align="top">&nbsp;209&nbsp;&nbsp;&nbsp;
</p>

**Jump to:** [December 2026](#december-2026) · [November 2026](#november-2026) · [About Trace](README.md)

<br>

## December 2026

<img src="images/month-2026-12.svg" alt="December 2026: 252 commits, shown by day" width="100%">


### 27 December: Link previews and clearer formulas

**Sunday** · 3 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `9bd3032` **Sharing:** Added a new link preview for the site, subjects and chapters.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `1065014` **Landing page:** Introduced the Try Free button, demo zoom and a shorter opening, and corrected topic jumps and a figure.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `e16700a` **Formulas:** Made scroll bars clearly visible on long formulas in answers and notes, and restored cut-off formulas in the demo.

---

### 26 December: Faster releases

**Saturday** · 5 commits

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `aa690c0` **Landing page:** Slowed the opening, and added previous and next controls to the Live Demo.
- `25d4e47` **Landing page:** Restored the original headline position.
- `d39da5e` **Landing page:** Refined the headline position.
- `db342b8` **Landing page:** Adjusted the headline and named CBSE PYQs in the introduction.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `495f779` **Releases:** Separated study content from the app and introduced automated builds.

---

### 25 December: New landing page

**Friday** · 1 commit

<img src="images/tag-added.svg" alt="Added" height="24">

- `22959e8` **Landing page:** Launched a new landing page with the app on the first screen and a self-running demo.

---

### 24 December: Question bank completeness

**Thursday** · 1 commit

<img src="images/tag-added.svg" alt="Added" height="24">

- `08c10d4` **Question bank:** Added 354 missing questions, and a check that prevents gaps from being published.

---

### 20 December: Notes and saving

**Sunday** · 4 commits

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `368bc7b` **Notes:** Added exact contents links, saving from exercises and clearer solutions.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `5d073f3` **Notes:** Saving is now immediate, and a double tap no longer undoes it.
- `193615c` **Notes:** Restored clicks blocked by the save control, and separated Keep Handy formulas.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `c22af20` **Releases:** Added automatic retries.

---

### 19 December: Reader zoom

**Saturday** · 3 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `ad577fa` **Reader:** Added whole-page zoom by pinch, keyboard and buttons.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `5b85615` **Notes:** Nested Quick Revision in the contents, and improved maths tables and integrals.
- `db9da57` **Reader:** Moved the zoom controls to the corner of the notes.

---

### 15 December: Account and reporting tools

**Tuesday** · 19 commits

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `9dea2db` **Plans:** A purchased plan now takes priority over tester access.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `4722c9d` **Releases:** Corrected a build step for the reporting connection.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `5173907` **Design:** Added the landing page mock-up and a square app icon.
- `1aa91fc` **Reporting:** Limited database connections.
- `827cb89` **Management:** Added paging to question review.
- `5573d1b` **Reporting:** Limited study activity to totals.
- `13b6bde` **Codebase:** Merged the main branch and aligned reporting with question review.
- `deda9c1` **Management:** Added tutor answers to question review.
- `18e2c5f` **Reporting:** Reduced the study data available to reporting.
- `dcffc6e` **Management:** Restored the section tabs on phones.
- `fe54a5c` **Management:** Refined the date control for tester access.
- `ba49b7d` **Management:** Refined navigation on phones.
- `e71047c` **Reporting:** Extended the information available to the owner.
- `d55865c` **Reporting:** Connected reporting to the hosted service.
- `e0260e3` **Reporting:** Improved the setup of the reporting connection.
- `17d04f2` **Reporting:** Added flexible read-only queries over prepared data.
- `20cdeb0` **Reporting:** Added a read-only reporting connection for the owner.
- `d62fa27` **Management:** Improved activity tables on narrow screens.
- `c07de29` **Management:** Added compact cards for phones.

---

### 14 December: Payment confirmation and terms

**Monday** · 4 commits

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `0b8c2fb` **Payments:** Confirmation now retries while Cashfree finalises a payment, and accepts Class 11 orders.
- `a1a54a5` **Terms:** Updated terms and refunds for Class 11 and 12, codes and plan periods.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `e70ce5f` **Terms:** Added a section on the accuracy of content and AI answers.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `2114237` **Chemistry:** Bond lines now meet their atoms in notes and answers.

---

### 13 December: Discount codes and small screens

**Sunday** · 18 commits

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `b57c8e5` **Reporting:** Added a dedicated payments section and tester end dates.
- `95e9125` **Discounts:** Discount codes can now be limited to one plan.
- `3c9041a` **Discounts:** Introduced discount codes with a percentage, class and end date.
- `5d5d567` **Partners:** Partners can now leave a team and keep their own code.
- `ec1c80e` **Reporting:** Separated complimentary access from real payments.
- `572bd35` **Reporting:** Combined payment totals, with a breakdown by class.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `8dda9c1` **Settings:** Made the support and feedback links more prominent.
- `6d4f7fd` **Home:** Fitted the home page on landscape tablets and short laptops.
- `b31f9ec` **Home:** Placed the class badge beside the logo on phones.
- `2c07aa3` **Class 11:** Refined the button's label.
- `7a30d81` **Class 11:** Introduced a compact Open All button.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `33f2af2` **Accounts:** Removed a message that flashed when switching class.
- `ee5e3aa` **Mobile:** Corrected layouts on 320-pixel phones.
- `d1bb005` **Management:** Corrected the layering of the breakdown.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `98ab3fc` **Management:** Restored the two-line plan layout.
- `09161e2` **Management:** Moved the class breakdown into the overview.
- `d87e2ee` **Management:** Displayed the plans of both classes side by side.
- `6380d6c` **Management:** Condensed the class summary.

---

### 12 December: Class 11 launch

**Saturday** · 41 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `2b2168b` **Class 11:** Added NCERT back exercises and Ask AI to the reader.
- `261bd66` **Class 11:** Launched Class 11.
- `1c6778c` **Class 11:** Added the AI tutor, based on Class 11 notes.

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `91ee55a` **Payments:** Order references now identify the class.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `203e83b` **Home:** Refined the position of the class badge.
- `0b486bc` **Home:** Centred the class badge on the logo.
- `2ec144d` **Class 11:** Improved class switching, and added a class badge to the home page.
- `a11a91b` **Class 11:** Refined 73 question figures after checking all 164.
- `6c99c0f` **Statistics:** Limited Statistics and Saved to the class being studied.
- `259995b` **Saved:** Displayed the class where questions from both are saved.
- `48f3b23` **Notes:** Applied the same treatment to every long question title.
- `2797b74` **Notes:** Separated long example titles into a label and a question.
- `4b8b59a` **Questions:** Matched question figures to the dark theme.
- `b8ac026` **Design:** Shortened the subtitles of chapter pages.
- `6f670b3` **Design:** Simplified the chapter tiles.
- `0e08d22` **Class 11:** Checked 596 note figures and corrected 28.
- `d33456a` **Class 11:** Kept saved questions, study time and statistics separate from Class 12.
- `b820db0` **Class 11:** Presented Physics examples in full NCERT wording.
- `b568839` **Class 11:** Checked 50 flagged Physics and Chemistry answers and noted errors in the book's key.
- `9c90d34` **Class 11:** Prepared site wording and order records, and checked 49 flagged Maths answers.
- `4fdd217` **Design:** Returned to the previous drawing for that chapter.
- `9f8b2d4` **Design:** Trialled a portrait for the same chapter.
- `9f9cf82` **Design:** Updated the drawing for the first Class 11 English chapter.
- `880d65e` **Design:** Restored the original Class 12 artwork, keeping the new drawings for Class 11.
- `9d72a42` **Notes:** Placed long inline formulas on their own line.
- `2550ccd` **Notes:** Presented domains and ranges as a table, and kept formulas whole.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `4ba28f0` **Accounts:** Saved the class chosen at sign-up for both classes.
- `b8f119f` **Accounts:** The chosen class now takes priority, and other tabs are notified.
- `eec454c` **Accounts:** Corrected class switching on the study address.
- `8694f5d` **Accounts:** Class 11 sign-ups now open Class 11 directly.
- `dfe7340` **Accounts:** The selected class now persists after switching.
- `d4a3a8f` **Class 11:** Corrected three figures in Chemistry and Maths.
- `5b4638e` **Class 11:** Menu links and tests now open the correct class.
- `f8b0736` **Class 11:** Corrected the counts on the Questions and Practice pages.
- `8ca4110` **Class 11:** Restored solved examples in Physics chapters 12–14 and refined figure cropping.
- `31cbe1a` **Class 11:** Corrected two author biographies and tightened ten figures.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `bc81759` **Figures:** Separated figure corrections by class and added a review sheet.
- `86b5663` **Statistics:** Named the class beside every chapter.
- `15653d2` **Figures:** Organised figure settings by subject and class.
- `da4e26b` **Figures:** Added exact cropping for figures surrounded by text.
- `fd027cc` **Documentation:** Updated the Class 11 launch checklist.

---

### 11 December: Class 11 preparation

**Friday** · 27 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `d2025c3` **Class 11:** Grouped chapters by CBSE unit with marks, and English by book.
- `d11a591` **Class 11:** Added NCERT and Exemplar tabs, with 3,521 questions and answers.
- `b9bda2d` **Class 11:** Added 2,430 worked answers, with 99 marked for further checking.
- `355f7f3` **Class 11:** Added a home page, chapter lists, a reader and a reading position for Class 11.
- `65c5545` **Class 11:** Extracted 2,430 NCERT and Exemplar questions.
- `a0ae613` **Class 11:** Added Chemistry notes for units 6–9, completing all 48 chapters.
- `3cda540` **Class 11:** Added Chemistry notes for units 2–5.

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `cf69865` **Class 11:** Selected two free chapters in every subject.
- `1437823` **Class 11:** Applied plan notices, reporting and referrals to each class separately.
- `426415b` **Class 11:** Prepared Class 11 plans, with a shared trial and separate paid time per class.
- `8a33d47` **Reporting:** Renamed the total payments figure.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `31d8577` **Design:** Redrew the chapter artwork and completed launch preparation for Class 11.
- `7b0f8d9` **Home:** The student's name now appears immediately.
- `cbe1c0a` **Teacher Connect:** Aligned the Beta label with the title.
- `5d928d4` **Teacher Connect:** Centred the Beta label.
- `aa4e009` **Teacher Connect:** Marked the Teacher page as Beta.
- `a49a290` **Notes:** Stacked formula lists line by line and added exercise prerequisites.
- `5d63498` **AI tutor:** Answers no longer point to book pages that are not shown.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `f9877de` **Releases:** Kept Class 11 question files out of releases until launch.
- `d8f6807` **Releases:** Kept Class 11 content out of releases until launch.
- `86b1448` **Releases:** Added safeguards that kept unreleased features private.
- `9ce2444` **Management:** Simplified the display of access by class.
- `4d5ffc5` **Management:** Added class totals to the overview.
- `a482db5` **Management:** Grouped plan information by class.
- `18bc7f9` **Management:** Added class and Class 11 plan information.
- `d3b655e` **Class 11:** Prepared all 48 chapters for the AI tutor.
- `a37689c` **Class 11:** Extended question extraction and answering to Class 11.

---

### 10 December: Class 11 notes

**Thursday** · 23 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `cba1ba5` **Class 11:** Added Maths notes for units 8–11.
- `6c5a67e` **Class 11:** Added Maths notes for units 1–4.
- `12fb895` **Class 11:** Added Physics notes for units 5–7.
- `e304112` **Class 11:** Added Physics notes for units 1–4.
- `3c812e8` **Class 11:** Added Physics notes for units 8–11.
- `3ceebe7` **Class 11:** Added English notes for Hornbill, units 1–6.
- `0399248` **Class 11:** Added Maths notes for units 12–14.
- `40e5b82` **Class 11:** Added Physics notes for units 12–14.
- `ccb8b40` **Class 11:** Added Maths notes for units 5–7.
- `265a53b` **Class 11:** Added English notes for Snapshots, units 7–11.
- `bd8efce` **Class 11:** Added the first Chemistry unit and improved figure cleaning.
- `6fe5c28` **Teacher Connect:** Added a teacher profile page.
- `8ffbc91` **Teacher Connect:** Added a teacher link to the sign-in page.

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `e1cbecc` **Reporting:** Displayed the total to the exact paisa.
- `99aa462` **Reporting:** Added the currency to the total.
- `d9b7a67` **Reporting:** Added total payments to the management area.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `dd821f9` **Teacher Connect:** Fixed the link to the corner of the page.
- `44dbbe6` **Teacher Connect:** Moved the teacher link to the student Teacher page.
- `10d23e4` **Teacher Connect:** Made a contact number part of teacher sign-up.
- `c46823a` **Teacher Connect:** The test builder now states what is missing before sending.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `f861f3e` **Class 11:** Extended the notes process to support Class 11.
- `2710ae6` **Codebase:** Merged the main branch into the feature branch.
- `eac4f75` **Codebase:** Merged the main branch into the feature branch.

---

### 9 December: Teacher Connect redesign

**Wednesday** · 44 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `dadd172` **Tests:** Added photo upload for complete answer sheets of up to 20 pages.
- `453ef80` **Teacher Connect:** Redesigned the home page with tabs, open tests and a class code to share.
- `a08e1a0` **Teacher Connect:** Added student and batch tables, and a three-step test builder.

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `22184cf` **Plans:** Set the free trial at one day for new sign-ups.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `89a9b5a` **Tests:** Completed the start panel's positioning.
- `8bd75bd` **Tests:** Adjusted the position of the start panel.
- `32ac5dc` **Tests:** Kept the start panel in view while scrolling.
- `4d2ca4c` **Tests:** Centred the start panel in its column.
- `8b60da5` **Tests:** Aligned the start panel with the first step.
- `5a14d05` **Teacher Connect:** Refined the subject menu, tables and logo alignment.
- `3a5a65c` **Teacher Connect:** Added student search and corrected clipped menus.
- `bd5c3c6` **Teacher Connect:** Adjusted spacing in the header.
- `171720d` **Teacher Connect:** Placed the class code and button on one line on phones.
- `f4cb187` **Teacher Connect:** Aligned the join button on phones.
- `7c5194b` **Home:** Added short chapter and question counts to each subject.
- `f143e7c` **Home:** Refined the size and alignment of subject tiles.
- `0c825b4` **Teacher Connect:** Replaced browser controls with Trace's own.
- `f03ef30` **Teacher Connect:** Updated the browser tab title.
- `1d9a092` **Home:** Simplified subject tiles on phones.
- `f7d6acd` **Teacher Connect:** Removed a duplicate button from the home page.
- `d5ef6be` **Teacher Connect:** Buttons now show progress until an action finishes.
- `54192fc` **Teacher Connect:** Organised results by status and batch.
- `96e600e` **Home:** Refined spacing on phones.
- `b40b654` **Home:** Added wide Questions and Practice buttons on phones.
- `8fa8949` **Teacher Connect:** Improved navigation in the test builder.
- `ed81ec8` **Teacher Connect:** Displayed full question cards in the picker, grouped by marks.
- `2b5f25d` **Teacher Connect:** Simplified the row for adding a student.
- `e9ecbbe` **Teacher Connect:** Standardised the text size of form fields.
- `f1e374d` **Teacher Connect:** Moved Sign Out to the top bar and New Test to Home and Tests.
- `2dd35ed` **Teacher Connect:** Adapted tables and steps for phones.
- `80cff9f` **Tests:** Added a summary panel on large screens.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `f0d04ef` **Design:** Restored styles for test setup and poems.
- `7e035f6` **Teacher Connect:** Menus near the top now open downward.
- `e915a89` **English:** Removed 23 questions from chapters no longer in the syllabus.
- `5e43a86` **Teacher Connect:** Teachers can open and answer tests in their own class.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `bb4af82` **Codebase:** Merged the main branch into the feature branch.
- `0d6d0fa` **Codebase:** Merged the main branch into the feature branch.
- `283b428` **Codebase:** Merged the main branch into the feature branch.
- `e8f72ea` **Documentation:** Recorded the demonstration refinements.
- `62c3b40` **Demonstration:** Refined the demonstration home page.
- `b466a4e` **Documentation:** Recorded the demonstration update.
- `fcdab44` **Demonstration:** Updated the demonstration environment.
- `ae7e520` **Codebase:** Merged the main branch into the Teacher Connect redesign.
- `1dc243f` **Documentation:** Recorded the Teacher Connect redesign.

---

### 8 December: Teacher Connect

**Tuesday** · 21 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `df00a2f` **Teacher Connect:** Added several subjects per batch and student.
- `937f00f` **Teacher Connect:** Added subjects, join requests and several classes per student.
- `8e80e00` **Teacher Connect:** Added an option to reveal or hide answers.
- `edb0d0b` **Teacher Connect:** Added answer modes, photo answers, marking, live classwork and deadlines.
- `b94418e` **Teacher Connect:** Launched classes, codes, batches, a test builder, homework and classwork.
- `aff9a12` **Notifications:** Added live notifications and instant switching between devices.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `b57d810` **Notes:** Set poems as verse, and organised test setup into clear steps.
- `ea28275` **Home:** Introduced a one-row top bar on phones.
- `75721b5` **Teacher Connect:** Enlarged the navigation icon and simplified the code field.
- `f365d0a` **Teacher Connect:** Displayed names and emails together in lists.
- `7a606ea` **Home:** Refined spacing around the logo on phones.
- `8708f6e` **Mobile:** Added space beside the Trace logo.
- `d93c9fe` **Home:** Moved the Feedback button on phones.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `fcadb34` **Management:** Reduced simultaneous database connections.
- `e4b27b0` **Teacher Connect:** Improved the layout, dashboard and join messages.
- `838ee0c` **Notes:** Bold text can now contain italics.
- `42560b8` **Reliability:** Pages recover automatically after a release.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `b1fbfe7` **Testing:** Added a local tool for testing student and teacher views.
- `2de5178` **Documentation:** Recorded the spacing change.
- `0cad4d6` **Security:** Applied request limits consistently across servers.
- `96a4791` **Hosting:** Moved to a higher hosting tier with quicker access checks.

---

### 7 December: Reading position across devices

**Monday** · 3 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `a846b6d` **Reader:** Kept the reading position across devices and added panel resizing on tablets.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `ef518d7` **Questions panel:** Matched unnumbered headings to the topic that contains them.
- `b30e888` **Questions panel:** Exercises now keep the questions of their topic.

---

### 6 December: Sign-up and contents

**Sunday** · 3 commits

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `bf3fe59` **Contents:** Presented exercises as a sub-row of their section.
- `76f39aa` **Contents:** Displayed exercise tags under closed sections.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `512baca` **Accounts:** Improved the first visit after sign-up, and accepted typed partner codes.

---

### 3 December: Mobile refinements

**Thursday** · 5 commits

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `44d9afe` **Plans:** The plans window now scrolls as one page on phones.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `b8b6a64` **Questions:** Listed options line by line and contained long formulas on phones.
- `038f282` **Mobile:** Reduced how often the larger-screen tip appears.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `531ed2d` **Demonstration:** Refined the demonstration environment.
- `bc4904c` **Demonstration:** Built an internal demonstration environment.

---

### 2 December: Payment reliability and chemistry notes

**Wednesday** · 21 commits

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `25d872c` **Payments:** Recorded payment and access in one step, with exact refunds and one open order per plan.
- `88b8b23` **Plans:** Shortened the list of included features on phones.
- `3b223ec` **Terms:** Clarified the conditions of free trials.
- `01a60df` **Plans:** Updated plan and sign-up wording.
- `462085e` **Terms:** Clarified that free trials may change.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `cecba95` **Notes:** Wrapped lines to the full pane, with scaled margins.
- `a142fd5` **AI tutor:** Limited subject references to those Trace offers.
- `30fc2fc` **Notes:** Used the full width available.
- `f1edc8d` **Practice:** Simplified the "Show 10 more" control.
- `1f1017d` **Practice:** Added separate paging for each marks section.
- `c0b9429` **Chemistry:** Added branched structures and full mechanisms, and improved voice input and resuming.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `294e40b` **Accounts:** Prevented merged devices from reappearing.
- `ec3a588` **Accounts:** Refined how device records are merged.
- `659f108` **Mobile:** Restored scrolling on the home page while a subject is open.
- `767542a` **Practice:** Corrected paging, and showed true totals for each marks group.
- `150e872` **Search:** Displayed formulas in results as readable text.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `0e353d2` **Notifications:** Added notifications to selected students.
- `bc117db` **Management:** Refined management sign-in.
- `14c9042` **Quality:** Matched the review tool to the live design and added a formula filter.
- `ad29b12` **Quality:** Built a tool for reviewing every published question.
- `4d51d9b` **Management:** Added a view-only role.

---

### 1 December: Statistics and formulas

**Tuesday** · 6 commits

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `8d26d94` **Mobile:** Adjusted how often the larger-screen tip appears.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `c71aad1` **Accounts:** Improved recognition of returning browsers.
- `147d95b` **Formulas:** Removed scroll bars from short inline formulas.
- `491f135` **Statistics:** Displayed the correct daily question limit.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `fbce292` **Quality:** Added NCERT and Exemplar review sheets.
- `05054b1` **Architecture:** Updated the system diagram.

---

<br>

## November 2026

<img src="images/month-2026-11.svg" alt="November 2026: 416 commits, shown by day" width="100%">


### 30 November: Past-question quality

**Monday** · 14 commits

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `6b983bc` **Past questions:** Updated question counts after merging.
- `f0e61fb` **Mobile:** Limited the larger-screen tip.
- `5ad0258` **AI tutor:** The tutor keeps to the open section, remembers more and retries failed replies.
- `c68d6d8` **Past questions:** Merged 416 further repeats, each verified.
- `1c9acf7` **Past questions:** Merged 102 repeats identified by matching images.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `83cc20b` **Quality:** Corrected the "Asked N×" line on review sheets.
- `bd9d990` **Past questions:** Repaired cut-off images, widened repeat detection and added "Asked N×" to review sheets.
- `28f0f25` **Accounts:** Merged device records from the same browser.
- `06f9f86` **Accounts:** Corrected duplicate device records.
- `eccfce3` **Past questions:** Extended images to include figures below the question.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `f11f930` **Management:** Displayed the plan and time remaining for each account.
- `8bc3d05` **Documentation:** Extended the record back to the first day.
- `6dba932` **Documentation:** Recorded every pass over the past-question data.
- `2409e14` **Architecture:** Set the diagram to the dark theme.

---

### 29 November: Pricing update

**Sunday** · 16 commits

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `d0c387f` **Plans:** Set the Boards plan at ₹169, with the monthly plan unchanged at ₹49.
- `97d05e5` **Plans:** Updated Boards pricing, and matched Assertion–Reason choices to each paper.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `f968d04` **Annotations:** Refined the annotations box.
- `47a2aad` **Past questions:** Merged 69 repeated questions.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `c1407a0` **Architecture:** Limited who can open the diagram.
- `c6119b2` **Architecture:** Updated the page heading.
- `c7acfbf` **Architecture:** Strengthened the outlines.
- `c58642e` **Architecture:** Staggered the rows for readability.
- `8b7c195` **Architecture:** Outlined each area.
- `de7a69b` **Architecture:** Aligned the diagram to a clean grid.
- `b46423d` **Architecture:** Added referrals, partners, study tools and notices.
- `7f65957` **Architecture:** Improved the spacing and labels.
- `492ba04` **Architecture:** Reordered the diagram around the whole system.
- `e03ea22` **Architecture:** Extended the master diagram to every component.
- `f87a45b` **Architecture:** Connected every part into one master diagram.
- `e339568` **Architecture:** Created an interactive map of the system.

---

### 28 November: Free trial

**Saturday** · 23 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `aa0fe2a` **Questions:** Added Ask AI to NCERT and Exemplar questions, and sorted saved questions by chapter.
- `7b9b9c3` **Chemistry:** Added an explanation below each reaction in units 7 and 8.

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `df24a48` **Plans:** Existing accounts begin their trial on their next visit.
- `20bfce3` **Plans:** Set the paid tutor allowance at 30 questions a day.
- `b7a439d` **Plans:** Displayed trial and plan end dates in Settings.
- `5102f14` **Plans:** Introduced a three-day free trial.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `a61270f` **Design:** Renamed Chat to AI and marks to annotations, and kept the reading position on return.
- `9721322` **Saved:** Several sources and tags can now be selected together.
- `bfac60b` **Saved:** Added a chapter filter and displayed Assertion–Reason choices.
- `ac4943d` **Design:** Applied title case to page titles.
- `f9cd1ab` **Contents:** Added position tracking for chapters without numbered headings.
- `e61291f` **Reader:** Long notes open progressively, with improvements to menus, resuming and notifications.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `eddd376` **Formulas:** Only formulas that are too wide now scroll.
- `687b6e2` **Mobile:** Corrected the menu, fitted the home page on one screen and lightened long chapters.
- `c6e48ef` **Formulas:** Displayed maths correctly in topic names.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `f0adc57` **Management:** Corrected device name capitalisation.
- `b0392e2` **Management:** Improved the accuracy of device records.
- `f47a44e` **Management:** Improved how devices are listed.
- `703d314` **Management:** Improved device recognition on Android.
- `709637c` **Management:** Improved device names.
- `9ec0d54` **Management:** Added device information for account support.
- `f1cfaca` **Security:** Added confirmations for plan changes and renewed sessions after security changes.
- `b7c742e` **Codebase:** Removed internal working files.

---

### 27 November: Reader performance

**Friday** · 4 commits

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `395930b` **Performance:** Removed a delay in formula-heavy chapters such as Integrals.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `9b73ca0` **Formulas:** Limited scroll bars to formulas that need them.
- `210a880` **Contents:** Removed stray number-only headings.
- `3d11558` **Reader:** Corrected formulas, options, menus, boxes and remembered tabs.

---

### 26 November: Hosting region

**Thursday** · 2 commits

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `e30ac07` **Hosting:** Moved application servers to Mumbai, next to the database.
- `0d9cdc5` **Performance:** Reduced background activity.

---

### 25 November: Account handling

**Wednesday** · 5 commits

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `11a89ec` **Partners:** Added flexible eligibility for partner codes.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `d7ddc70` **Accounts:** A new sign-in after deletion now starts a new account.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `3235e3d` **Partners:** Corrected how returning partners are added.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `7f36557` **Accounts:** Clarified sign-in after an account is deleted.
- `fa42de2` **Accounts:** Extended account deletion to all related data.

---

### 24 November: Public chapter pages

**Tuesday** · 13 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `bc9b6fc` **Accounts:** Students can move between devices without signing out.
- `5cfb0a0` **Accounts:** Introduced one active device for each account.
- `c994e56` **Site:** Added public pages for every subject and chapter, with statistics and sample answers.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `e2750e5` **Accounts:** Withdrew automatic sign-out on other devices.
- `8e7b048` **Site:** Improved the sample questions on public pages.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `58f8f4c` **Formulas:** Extended the repairs to NCERT questions, ending with no rendering errors.
- `7e517af` **Exemplar:** Repaired formulas and options damaged during extraction.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `18116a1` **Security:** Improved session validation.
- `406a7f5` **Releases:** Reduced build time from 100 to 74 seconds.
- `e1b3516` **Site:** Consolidated the site under one main address.
- `e2e5fa3` **Security:** Strengthened the protection of answers.
- `bb2182a` **Analytics:** Improved the accuracy of active-student figures.
- `0632352` **Analytics:** Separated NCERT and Exemplar activity from past questions.

---

### 23 November: Feedback

**Monday** · 10 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `36049a5` **Feedback:** Added a permanent Feedback button to the home page.
- `f4efd14` **Feedback:** Added a feedback form, and refined the tutor, upgrade prompts and landing page.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `cfd90ff` **Performance:** Smoother scrolling in long notes, with a tidier exercise box.
- `1ae2f2d` **Landing page:** Refined the opening text and organised referral data.
- `4507c0b` **Feedback:** Reduced how often feedback is requested.
- `39cb45e` **Home:** Repositioned the Feedback button and fitted badges on small phones.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `927b8cc` **Notes:** Corrected question labels in the exercise box.
- `e4d74bf` **Feedback:** Corrected a problem that prevented feedback from being saved.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `a7b1a6b` **Database:** Organised partner data.
- `560a839` **Quality:** Created printable review sheets for each subject.

---

### 22 November: Questions tab refinements

**Sunday** · 16 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `d0ec335` **Saved:** Added a filter by question type.
- `8baa54f` **Questions:** Added saving, completion ticks and MCQ buttons to NCERT and Exemplar questions.
- `ebc914e` **Questions:** Added figures to textbook questions, cropped from the page.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `282302e` **Navigation:** Renamed PYQs to Questions throughout the app.
- `7adb5bf` **Navigation:** Renamed the past questions entry point to Practice.
- `f3f6166` **Saved:** Combined the filters into one labelled panel.
- `f0414b9` **Questions:** Fitted every figure to its drawing.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `896bf6a` **Mobile:** Typing no longer zooms the page, and the background stays still behind the plans window.
- `afd43a4` **Questions:** Improved filter placement on short screens.
- `31c3295` **Questions:** Corrected menus that were cut off in the filters.
- `0622033` **Questions:** Removed invalid options from extracted questions.
- `fb22ce7` **Questions:** Corrected figures now replace older saved copies.
- `3d2ac75` **Electrochemistry:** Tightened the graphs in an Exemplar question.
- `b1c784a` **Questions:** Corrected a Physics figure and rechecked figure-based answers.
- `cdc469d` **Releases:** Included the new question files in releases.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `5df4f64` **Quality:** Prepared a review of figure-based answers.

---

### 21 November: NCERT and Exemplar questions

**Saturday** · 38 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `5983ed0` **Questions:** Added answers to all 2,796 questions.
- `2c627e9` **Questions:** Added 2,796 NCERT and Exemplar questions.
- `3b3356a` **Questions:** Added a choice of PYQs, NCERT or Exemplar, a new question view and tables in answers.
- `1fb8e01` **Chemistry:** Answers now include drawn structures and organic reactions.

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `3561486` **Partners:** Measured the pricing period from account creation.
- `0cee180` **Checkout:** Added a code field, and returned the referral reward to ₹49 for every three paid sign-ups.
- `1d3c6a8` **Partners:** Clarified when settlement begins.
- `fc2c9fc` **Partners:** Clarified payout destinations in the terms.
- `60f9a70` **Partners:** Clarified settlement timing in the terms.
- `d8faf7d` **Partners:** Aligned partner sales with the same three-day period.
- `cc25a73` **Partners:** Limited partner pricing to the first three days after sign-up.
- `c7258d0` **Partners:** Displayed the time remaining on a contract.
- `7f7d38c` **Partners:** Standardised partner codes to letters and numbers.
- `e58a041` **Partners:** Refined partner code formats and team codes.
- `7494974` **Partners:** Published the partner terms.
- `747abcf` **Partners:** Added payout details and a phone layout.
- `e480228` **Partners:** Displayed contract dates on the dashboard.
- `65aa9e3` **Partners:** Simplified the partner dashboard around payouts.
- `b6beea6` **Partners:** Added shared codes and dashboards for partner teams.
- `6f3b6e6` **Partners:** Launched a partner programme with a dashboard and reduced student pricing.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `e951e65` **Questions:** Displayed NCERT's key wherever an answer differs from it.
- `0db61e4` **Checkout:** Refined the labels of the code field.
- `4044ff5` **Partners:** Simplified the dashboard notes.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `e98a266` **Plans:** Corrected upgrade credit for students already on the Boards plan.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `1e72520` **Questions:** Built the extraction of NCERT exercises and Exemplar problems.
- `15793f5` **Questions:** Documented the plan for the Questions tab.
- `34a8593` **Exemplar:** Limited the tool to Class 12 by default.
- `e6200aa` **Exemplar:** Set the Class 12 books for each subject.
- `18ce518` **Exemplar:** Extended the search across book parts.
- `868aea3` **Exemplar:** Corrected the naming of source files.
- `3abc33d` **Exemplar:** Added retries for slow downloads.
- `e31657e` **Exemplar:** Added progress reporting to the tool.
- `1dc791e` **Exemplar:** Added a tool to collect the official Exemplar books.
- `41a050c` **Documentation:** Recorded the security and functionality review.
- `c33364c` **Security:** Completed a security review covering limits, payments, sign-in and saved data.
- `8b084cb` **Accounts:** Protected completed sign-up details from being resubmitted.
- `91386b9` **Releases:** Skipped unchanged content to shorten releases.
- `a860e6a` **Management:** Simplified adding a partner.

---

### 20 November: Payments move to Cashfree

**Friday** · 16 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `ada0dd4` **Home:** Added a statistics shortcut, and a camera or upload choice on phones.

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `9fe2dbc` **Referrals:** Set the referral reward at ₹39 for every three paid sign-ups.
- `df84123` **Payments:** Removed the contact number step to keep checkout short.
- `4945f70` **Payments:** Trialled a contact number step before the first payment.
- `bcec03e` **Payments:** Explained the payee name that UPI apps may show.
- `5787ca1` **Payments:** Payments made in a UPI app are confirmed on returning to any page.
- `4666263` **Payments:** Removed the last reference to Razorpay.
- `7cfa90d` **Payments:** Migrated from Razorpay to Cashfree, with server-side verification and signed notifications.
- `54e5434` **Plans:** Aligned both plan cards row by row on phones.
- `c253358` **Plans:** Aligned the prices of both plans on phones.
- `e92c9bc` **Plans:** Centred the price on phones.
- `3a72573` **Plans:** Introduced a phone layout for the plans window and limited how often it opens.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `fefe3a0` **Management:** Corrected table scrolling after data loads.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `c8607c1` **Security:** Added a further confirmation before account deletion.
- `3cf63da` **Management:** Added account deletion with confirmation.
- `51dc351` **Accounts:** Added a tool for account deletion requests.

---

### 19 November: English questions and payment receipt

**Thursday** · 13 commits

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `b96a647` **Payments:** Added a thank-you page after payment on phones.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `4a362c5` **Past questions:** Completed the English split with separate schemes and answers, and split 17 Physics and Maths questions.
- `33d2e8f` **Reader:** Displayed chapter names in title case in browser tabs.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `8c84839` **English:** Each part of a split question now carries its own marks.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `c62af9e` **Quality:** Question counts are now generated from the data at every release.
- `6c3b6c4` **Paper processing:** Documented exceptions in compound questions.
- `ee2151e` **Paper processing:** Added a tool for the remaining either/or cards.
- `e4715ed` **English:** Extended the separation to "answer any" question sets.
- `8b6a24f` **English:** Began separating questions with internal choices.
- `76242ad` **Documentation:** Updated the changelog.
- `143e63b` **Management:** Added data export.
- `bc2e9ff` **Management:** Improved scrolling in wide tables.
- `df4c2da` **Analytics:** Added traffic sources to visitor statistics.

---

### 18 November: Refer & Earn and plan upgrades

**Wednesday** · 29 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `b4d62d3` **Home:** The latest notification now appears on arrival.

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `a1d73bc` **Plans:** Added "Continue for free" to every upgrade window.
- `1faadac` **Plans:** Widened the "Continue for free" button.
- `349948b` **Payments:** Access opens immediately after payment.
- `9978edb` **Plans:** Clearly marked the free chapters.
- `867bd23` **Plans:** Set tutor allowances at 35 questions a day on paid plans and 5 on the free plan.
- `bd50c9d` **Referrals:** Renamed the programme Refer & Earn, with its own page.
- `88da92c` **Referrals:** Introduced a referral programme, and refined the landing page and filters.
- `9206649` **Plans:** Showed plan options after a plan expires.
- `e59e4e1` **Checkout:** Matched the Razorpay window to Trace's black theme.
- `c6b4f4c` **Plans:** Monthly payments count towards the Boards plan, and four complete it.
- `e1f3fb6` **Payments:** Unfinished orders are reused only at the current price.
- `03eb210` **Plans:** Displayed the currency on both prices.
- `fa003b6` **Plans:** Simplified the upgrade card and its price comparison.
- `c8b7b4a` **Checkout:** Added the Trace logo to the Razorpay window.
- `b22dd66` **Plans:** Upgrades now credit the ₹49 monthly price, with a clearer price display.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `ac44203` **Referrals:** Corrected the capitalisation of the programme name.
- `7d930f4` **Landing page:** Restored the earlier opening section.
- `939e801` **Mobile:** Enlarged the greeting and centred notifications.
- `6d8d887` **Performance:** Faster navigation and plan checks, with answers loaded on demand and unfinished orders reused.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `13bad6b` **Plans:** Removed a brief flash of the new-customer plans.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `7952664` **Management:** Added a control for the notification pop-out.
- `69b6700` **Codebase:** Moved marketing material to a separate repository.
- `f35b951` **Management:** Corrected the daily-limit indicator for paid accounts.
- `ef19da1` **Management:** Added referral reporting.
- `5ee2415` **Analytics:** Excluded testers from visitor statistics.
- `2a64b76` **Analytics:** Added date ranges and charts to visitor statistics.
- `139e950` **Analytics:** Added anonymous visitor statistics.
- `09dc197` **Documentation:** Recorded changes to Chemistry chapters.

---

### 17 November: Plans and payments

**Tuesday** · 61 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `6c06e50` **Notifications:** Added a notification bell, and an upgrade from the monthly to the Boards plan.
- `09c16ea` **App:** Trace can be installed as an app and reopens where the student left off.
- `ecff1ba` **Support:** Added a feedback address to Settings, policies and the landing page.
- `c7f619c` **Reader:** Added an annotation tip and a Practice shortcut.
- `15cc81f` **Tests:** Added saving during a test and a Marked Done tab.

<img src="images/tag-payments.svg" alt="Plans and payments" height="24">

- `c3164d2` **Plans:** Upgrades now charge the difference instead of refunding the first plan.
- `38940b1` **Payments:** Added Razorpay notifications for completed payments and refunds.
- `1470fdf` **Payments:** Replaced Dodo Payments with Razorpay Standard Checkout.
- `4425565` **Plans:** Restored the once-per-visit rule for the welcome plans.
- `7ee9738` **Plans:** Counted each page load as a visit for the welcome plans.
- `e1afc24` **Plans:** Limited the welcome plans to a new account's first three visits.
- `c9e0df3` **Plans:** Added a plans window for new accounts, with the option to continue for free.
- `c4c556b` **Plans:** Named plans after the board exam year they cover.
- `1eaf622` **Plans:** Added a reminder before a plan ends, and account deletion.
- `13a52e8` **Checkout:** Refined the upgrade window and rechecked payment on return from checkout.
- `4f6ae80` **Checkout:** Confirmed payments even when the browser tab is closed early.
- `13390c9` **Policies:** Clarified the refund policy, with payment problems still refunded.
- `12d35de` **Checkout:** Listed the accepted payment methods: UPI, cards and Apple Pay.
- `f109309` **Plans:** Extended tester access and simplified the free-plan wording.
- `2c6769e` **Policies:** Published the privacy policy, terms of use and refund policy, and applied plan access to content.
- `d4f1ba0` **Plans:** Introduced the upgrade window, locked chapters and daily tutor allowances.
- `6f610e1` **Plans:** Launched free and full plans, with checkout by Dodo Payments and two open chapters in every subject.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `462d1ee` **Past questions:** Rechecked topics across Chemistry, Physics and Maths.
- `61f6610` **Questions:** Renamed the "I'm stuck" button to "Ask AI".
- `f487dae` **App:** Offered installation on every device from Settings.
- `a318061` **Landing page:** Listed every feature and added a section on timed tests.
- `3c3abe4` **Site:** Refined the opening of the description.
- `cfd3064` **Site:** Shortened the subject list in the description.
- `6417c30` **Site:** Refined the description of the tutor.
- `4c734fa` **Site:** Refined the description of the notes.
- `8bb8511` **Site:** Named all four subjects in the description.
- `db0863e` **Settings:** The plan card now appears without delay.
- `8fa19d7` **Design:** Replaced browser menus with Trace's own in the filters.
- `4a38739` **Mobile:** Fitted the home greeting on one line.
- `dfd4c1f` **Site:** Updated the site title.
- `d9f842c` **Site:** Added timed tests and the tutor to the description.
- `61ac187` **Site:** Sharpened the site description.
- `f4a5acf` **Site:** Updated the title, description and keywords.
- `3c27721` **Accounts:** Routed deletion requests through support.
- `eb3f93e` **Accounts:** Signing out now returns to the landing page.
- `d21e0bd` **Design:** Enlarged the tiles on the past questions and Practice pages.
- `39ffaa7` **Past questions:** Subject tiles now open the questions page directly.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `6665272` **Past questions:** Corrected how topic numbers are read from sections.
- `0bbcd99` **Mobile:** Long inline formulas now scroll in place.
- `fb0bec6` **Accounts:** New accounts are no longer returned to the details form.
- `fcf1363` **Accounts:** Corrected a case where signing out did not complete.
- `8015718` **Accounts:** Cleared outdated sign-ins and refined when plans and install prompts appear.
- `1434bc9` **Accounts:** Signing out now applies across all Trace addresses.
- `f90a890` **Accounts:** Made sign-in and sign-out dependable after a release.
- `364f9f3` **Mobile:** Restored the larger-screen notice for first visits.
- `ed9c05e` **Mobile:** Corrected the chapter top bar and the install hint.
- `c313005` **Management:** Changes now appear immediately and repeated clicks are ignored.
- `eaf60d5` **Reader:** Removed duplicate headings from the contents and corrected alignment.
- `dc90d4e` **Maths:** Repaired 109 questions after a visual review and split 38 either/or questions.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `fd5400a` **Documentation:** Documented the Maths review and topic check.
- `34c529e` **Quality:** Improved the topic-checking tool.
- `e8a991f` **Quality:** Added a tool to recheck question topics.
- `8efa0c5` **Codebase:** Added draft and review notes.
- `8e1816d` **Database:** Removed unnecessary connection warnings.
- `f7e4809` **Codebase:** Updated the deployment tool.
- `7f2b6b6` **Documentation:** Recorded the Maths repairs.

---

### 16 November: Tests and annotations

**Monday** · 8 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `30f6188` **Annotations:** Added highlights, Important and Doubt marks, and personal notes.
- `58aa82b` **Tests:** Added timed board-pattern papers, chapter tests and MCQ drills with saved scores.
- `54f85d0` **Questions:** Added answerable MCQs and a Saved page with tags and notes.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `e6c681f` **Mobile:** Introduced dedicated layouts for phones and tablets.
- `63f6cd8` **Reader:** Added board marks to chapter pages, and refined formula fonts and panels.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `e90d3bd` **Past questions:** Repaired clipped images, standardised print size and separated Questions from Practice.
- `79cfb43` **Accounts:** Resolved repeated profile steps and added sign-out to Settings.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `2cadff9` **Management:** Rebuilt management pages, and grouped student statistics by subject.

---

### 15 November: Limited testing

**Sunday** · 3 commits

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `a94ce49` **Accounts:** Returned to invited testers while sign-up was refined.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `096bbea` **Accounts:** Rechecked profiles before showing the details form, and reduced database work.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `c420955` **Management:** Added a waiting list with approvals.

---

### 13 November: Past questions in every subject

**Friday** · 58 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `4867b2b` **Past questions:** Added a completion tick to every past question, synchronised to the account.
- `2b95f7a` **Accounts:** Opened sign-up to anyone with a Google account.
- `38a6f7d` **Practice:** Introduced a redesigned Practice page with study modes and self-marking.
- `b652f0b` **English:** Released past questions, with Reading and Writing as their own sections.
- `d363f05` **Maths:** Released 1,723 past questions with marking schemes and answers.
- `85b73b4` **Physics:** Released 1,579 past questions from 78 papers, with marking schemes and answers.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `30f4bbe` **Performance:** Removed a delay caused by usage counting.
- `6fbe2b0` **Chapters:** Displayed question counts on chapter cards in every subject.
- `f6272a3` **Home:** Displayed chapter and question counts on every subject.
- `8da7ddd` **Past questions:** Made the completion tick visible by default.
- `cb4bef6` **Practice:** Restored the earlier Practice page while a fuller design is planned.
- `3d4ecc2` **Home:** Offered Study or past questions on every subject, and grouped Chemistry chapters by branch.
- `f547b06` **Home:** Showed past questions as available for Physics, Maths and English.
- `38c8bf0` **Quality:** Checked every past answer and rewrote those that disagreed with the marking scheme.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `9f52597` **English:** Corrected a release step that left out English past questions.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `5334f3a` **Content:** Restored chapter preloading and added protection for content images.
- `74835f8` **Security:** Added content usage limits and stronger protection for management sign-in.
- `7dd5591` **Security:** Applied usage limits consistently for each account.
- `0006d57` **Documentation:** Documented the paper-processing tool and the challenges of CBSE papers.
- `be1f225` **Documentation:** Recorded the home page and Chemistry changes.
- `4151fe3` **Documentation:** Recorded eight corrected marking-scheme matches.
- `b330feb` **Codebase:** Organised source papers and textbooks by subject.
- `a9e1e88` **Quality:** Added a check that each answer agrees with its marking scheme.
- `ca5f2d8` **English:** Added a dedicated process for English papers, with literature answers based on the marking scheme.
- `a735a08` **Documentation:** Recorded the completion of Physics.
- `41beeec` **Paper processing:** Extended the second method to marking schemes.
- `f061a04` **Paper processing:** Corrected the header area for Chemistry papers.
- `aee2ea9` **Paper processing:** Added the format of the Chemistry 2022 Term 2 paper.
- `5d478f5` **Paper processing:** Added a faster processing mode.
- `4a3059e` **Paper processing:** Limited re-answering to corrected questions.
- `8a91686` **Paper processing:** Improved network reliability and separated corrected either/or questions.
- `e29d996` **Paper processing:** Improved error handling and retries.
- `3186efa` **Paper processing:** Added a second method for papers with irregular layouts.
- `4dc979f` **Paper processing:** Improved detection of where a marking scheme begins.
- `e731ae0` **Paper processing:** Prevented boxes inside answers from being treated as table edges.
- `38bea80` **Paper processing:** Excluded numbered instructions from marking schemes.
- `8edda5f` **Paper processing:** Corrected spacing, columns and symbol fonts in Maths papers.
- `bfb6a09` **Paper processing:** Added automated correction of flagged images.
- `ee009ff` **Paper processing:** Tightened marking-scheme images to their table rows.
- `9cced13` **Paper processing:** Corrected column detection, with all 78 Physics papers passing.
- `82e86e8` **Paper processing:** Improved reading of numbers in the margin.
- `ac8fe71` **Paper processing:** Added the paper formats for Maths and Chemistry.
- `7a3e218` **Paper processing:** Improved reading of boxed question numbers.
- `a35dbf1` **Past questions:** Extended the panel, Practice and chat to support any subject.
- `24bf40d` **Paper processing:** Added automated answers and chapter tagging.
- `1f0bff6` **Paper processing:** Removed duplicate Hindi pages and repaired gaps in marking schemes.
- `bc1321f` **Paper processing:** Improved marking schemes in scanned papers.
- `614716d` **Paper processing:** Removed QR codes inside images while preserving diagrams.
- `454248d` **Paper processing:** Produced a separate image for each choice in either/or questions.
- `1d335cd` **Paper processing:** Added cutting of marking schemes for each set.
- `7e69d61` **Paper processing:** Added automated validation of question images.
- `2f6cbf9` **Paper processing:** Improved line detection and removed QR codes and specks.
- `3b9d6dd` **Paper processing:** Improved footers, three-digit numbers and Hindi font detection.
- `198d690` **Paper processing:** Ignored stray print marks and empty strips.
- `67f1895` **Paper processing:** Added parallel processing, a content check and protection for earlier results.
- `c8140b5` **Paper processing:** Made number matching tolerant of scanning errors.
- `df44ab5` **Paper processing:** Improved separation of English and Hindi pages.
- `02bcbfb` **Paper processing:** Improved detection of question numbers, sections and either/or questions.

---

### 12 November: All four subjects and asktrace.app

**Thursday** · 31 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `24f99b8` **Design:** Added a drawing for every chapter, and question cards for worked examples.
- `4128a96` **AI tutor:** Added one tutor for every subject on the home page, with progress across subjects.
- `52f43bf` **Subjects:** Launched notes and chapter chat for Physics, Maths and English.
- `2ae6502` **Notes:** Added Class 12 notes for Maths (13 units) and English (19 chapters).
- `58f4ac9` **Accounts:** Added Progress and Settings pages, study time tracking and a chosen name.
- `8793990` **Design:** Added a loading screen for study pages.
- `c3a56e1` **Design:** Added a reading progress bar, loading animation and press feedback.
- `1a6756b` **Accounts:** Saved reading position, chapter chats and highlights to the account.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `5e982bc` **Notes:** Added enlargeable figures and question cards with folded solutions.
- `0ff1995` **Physics:** Rewrote the notes for all 14 Class 12 chapters to the Chemistry standard.
- `c54d7de` **Home:** Simplified the opening section to fill the first screen.
- `2896f13` **AI tutor:** Upgraded the tutor model and set a daily question allowance for testers.
- `670ec8e` **Performance:** Served prebuilt pages directly, with long-term caching.
- `9de3d10` **Past questions:** Split eight either/or pairs that were stored as single cards.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `87a3aae` **Accounts:** Fixed a profile step that could repeat.
- `7f094d7` **Management:** Corrected sign-in on the management address.
- `c8372e6` **Past questions:** Applied 490 verified corrections, carried across to repeated questions.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `391b9a8` **Paper processing:** Built the first version of the tool that cuts CBSE papers into questions, starting with Physics.
- `39b792d` **Security:** Strengthened session handling.
- `9791271` **Codebase:** Stopped tracking an internal working file.
- `186133f` **Documentation:** Updated the changelog for the hosting move and question corrections.
- `67e1562` **Hosting:** Launched asktrace.app on Cloudflare.
- `d9d742f` **Hosting:** Adapted sign-in checks to the new platform.
- `ea75906` **Hosting:** Automated secure configuration with fresh session keys.
- `f16d422` **Hosting:** Separated secure configuration into its own step.
- `ff4b62b` **Hosting:** Configured the database connection for the new platform.
- `6599ac2` **Hosting:** Made the setup script tolerant of input mistakes.
- `ea452f2` **Hosting:** Ensured a fresh build before the first release.
- `f7ba1c3` **Hosting:** Added separate addresses for study and management.
- `34182fa` **Documentation:** Recorded the first version of the architecture.
- `ebf46b7` **Hosting:** Moved the answering service into the main application and prepared the Cloudflare build.

---

### 11 November: Chemistry corrections

**Wednesday** · 11 commits

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `ff6894d` **Past questions:** Corrected cards in batches 52–57.
- `6af032a` **Past questions:** Corrected cards in batches 48–51.
- `05e98b5` **Past questions:** Corrected cards in batches 45–47.
- `a405ad1` **Past questions:** Corrected cards in batches 39, 42 and 44.
- `ea06a99` **Past questions:** Corrected cards in batches 37, 40–41 and 43.
- `e4c9819` **Past questions:** Corrected cards in batches 33–34, 36 and 38.
- `461960a` **Past questions:** Corrected cards in batches 26, 29, 31–32 and 35.
- `b286c02` **Past questions:** Corrected cards in batches 25, 27–28 and 30.
- `925b109` **Past questions:** Corrected cards in batches 4, 19–20, 22 and 24.
- `4448423` **Past questions:** Corrected cards in batches 17–18, 21 and 23.
- `84e1022` **Past questions:** Corrected cards in batches 4 (part), 11, 14 and 16.

---

### 10 November: Question clean-up

**Tuesday** · 5 commits

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `f82bbbf` **Past questions:** Cleaned the text of 224 cards and applied the first batch of corrections.
- `af45acb` **Past questions:** Separated either/or questions at the printed divider, rebuilt images and reduced their size.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `b30a2a2` **Past questions:** Corrected cards in batches 5–6, 10, 12–13 and 15.
- `2982c8d` **Past questions:** Corrected cards in batches 2–3 and 7–9.
- `5aa4c53` **Past questions:** Restored missing MCQ option letters.

---

### 9 November: Chapter insights

**Monday** · 3 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `ccb8d92` **Insights:** Added chapter insights, and adapted management pages for phones.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `b7fba56` **Site:** Updated the page title.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `8c38aa0` **Management:** Added access removal and a scrolling activity list.

---

### 8 November: New design and sign-in

**Sunday** · 31 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `dd12843` **Privacy:** Published a privacy page and linked it from sign-up.
- `c7a524c` **Accounts:** Added a short profile step after sign-in and tester approval.
- `1b3cfbc` **Site:** Added metadata, icons, a sitemap, an app manifest, a share card and brand logos.
- `9a255d6` **Accounts:** Added Google sign-in for invited testers and a management area, and moved the app to its own address.
- `f348d67` **AI tutor:** Added streamed answers and notes-first citations, with an introduction page and question fixes.
- `e89d3a9` **Design:** Introduced the dark interface and tools for reviewing past questions.

<img src="images/tag-improved.svg" alt="Improved" height="24">

- `bad47ba` **Sharing:** Refined the link preview description.
- `0ac0b21` **Sharing:** Shortened the link preview title and description.
- `316f549` **Performance:** Served pages statically and removed unnecessary redraws.
- `1234807` **Sharing:** Adopted a dedicated link preview image.
- `5d50873` **Past questions:** Prioritised reviewed images, and improved references, resuming and PDF speed.
- `87722ed` **AI tutor:** Answers now lead with the notes, show NCERT on request and find chapters faster.
- `74b172a` **AI tutor:** Reduced response time through connection reuse and simpler chapter selection.
- `1ae083b` **Introduction:** Refined the arrow and stated the years covered by past questions.
- `794e69d` **Past questions:** Verified all 66 Chemistry papers: images, marking schemes, text, options and chapters.
- `7766b39` **Introduction:** Linked the two product previews with an arrow and widened the notes.
- `bdccaac` **Performance:** Delivered faster answers and voice input, lighter pages and access-controlled content.

<img src="images/tag-fixed.svg" alt="Fixed" height="24">

- `32368cb` **Content:** Restored figure access for the answering service.
- `f60a523` **Accounts:** Access granted to a tester now takes effect on refresh.
- `e628227` **Past questions:** Resolved the remaining Chemistry audit findings and repaired damaged formulas.
- `3b690df` **Past questions:** Applied the third set of audit corrections.
- `11a027f` **Past questions:** Applied the second set of audit corrections.
- `f0e5cff` **Past questions:** Applied the first set of audit corrections.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `046e33a` **Security:** Restricted access to internal endpoints and started the changelog.
- `c4b408f` **Site:** Set the public site address.
- `5f0aa6d` **Management:** Added recent activity and usage reporting.
- `81478fb` **Codebase:** Removed unused styles, code and an orphaned page.
- `18cac70` **Documentation:** Recorded the hosting change.
- `ee8eb6d` **Hosting:** Moved the answering service to Singapore.
- `533a9eb` **Past questions:** Recorded the corrections identified by the audit.
- `3ff754d` **Security:** Unified how sessions and the API are authenticated.

---

### 7 November: First complete notes

**Saturday** · 3 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `b25acdf` **Past questions:** Added Chemistry answers and exact question images, and prepared hosting.
- `9ad8404` **Physics and Maths:** Added the first notes, past-question extraction, marking-scheme matching and a practice view.
- `0107152` **Notes:** Added notes for every Class 12 Chemistry unit, a PDF reader and answers based on the notes.

---

### 5 November: Project start

**Thursday** · 3 commits

<img src="images/tag-added.svg" alt="Added" height="24">

- `c7ecc5f` **AI tutor:** Added tutor answers, chapter routing and a new interface.
- `80e5288` **Reader:** Added the chapter parser, the first reader interface and keyword search.

<img src="images/tag-engineering.svg" alt="Engineering" height="24">

- `92be880` **Project:** Set up the repository, database and core schema.

<br>

<p align="center">
  <a href="#november-2026">November</a> · <a href="#december-2026">December</a> · <a href="README.md">About Trace</a> · <a href="https://asktrace.app">asktrace.app</a>
</p>
