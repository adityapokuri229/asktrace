# Changelog

All notable changes to [Trace](https://asktrace.app), newest first. This log covers the 667 commits made in the private code repository between 5 November and 27 December 2026. Related commits are described together.

## Payments at a glance

| Date | Change |
|---|---|
| [17 November](#17-november-plans-and-payments) | Free and paid plans launch. Dodo Payments is the first provider, replaced the same day by Razorpay. |
| [18 November](#18-november-refer--earn-and-plan-upgrades) | Refer & Earn, and upgrades that charge only the difference. |
| [20 November](#20-november-payments-move-to-cashfree) | Payments move from Razorpay to Cashfree. |
| [21 November](#21-november-ncert-and-exemplar-questions) | Partner programme, and codes at checkout. |
| [28 November](#28-november-free-trial) | Free trial of the full app. |
| [29 November](#29-november-pricing-update) | The plan until the board exams is reduced from ₹199 to ₹169. |
| [2 December](#2-december-payment-reliability-and-chemistry-notes) | Single-step payment records, exact refunds and protection from duplicate charges. |
| [12 December](#12-december-class-11-launch) | Separate Class 11 plans. |
| [13 December](#13-december-discount-codes-and-small-screens) | Discount codes. |

## December 2026

251 commits

### 27 December: Landing page refinements and link previews

<sub>2 commits</sub>

**Added**

- Link previews for the site, every subject and every chapter, with a new image, title and description.
- Page zoom inside the landing page demo, matching the zoom in the app.

**Improved**

- Shortened the landing page opening. On phones, the page now moves to the demo when the opening ends.
- Introduced a "Try Free" button for new visitors and a more prominent "Live Demo" button.

**Fixed**

- Corrected page jumps when switching topics in the demo.
- Re-cropped the Daniell cell diagram in Electrochemistry.

### 26 December: Faster releases

<sub>5 commits</sub>

**Improved**

- The landing page demo now presents the app automatically, with previous and next controls.
- Refined the headline, wording and buttons.

**Engineering**

- Separated study content from the application, so each can be released independently.
- Moved application builds to an automated pipeline.

### 25 December: New landing page

<sub>1 commit</sub>

**Added**

- A redesigned landing page that places the working app on the first screen, with real chapters to open and a self-running demo.

### 24 December: Question bank completeness

<sub>1 commit</sub>

**Added**

- 354 NCERT and Exemplar questions that were missing from the question bank.

**Engineering**

- A publishing check that stops a release if question numbers from the book are missing.

### 20 December: Notes and saving

<sub>4 commits</sub>

**Added**

- Exercise questions can be saved directly from the notes.

**Improved**

- Contents links open the exact heading, formula tables are centred and worked solutions are easier to read.
- The AI tutor asks which topic is meant when a question is ambiguous.

**Fixed**

- Restored buttons in the notes that did not respond to clicks.

**Engineering**

- Automatic retries for releases.

### 19 December: Reader zoom

<sub>3 commits</sub>

**Added**

- Whole-page zoom in the reader, by pinch, keyboard or on-screen controls.

**Improved**

- Quick Revision is nested in the contents, tables show maths at full size and integrals have one row each.

### 15 December: Account and reporting tools

<sub>19 commits</sub>

**Added**

- A read-only reporting connection for the owner, covering payments, subscriptions and sign-ups.

**Improved**

- Management pages adapted for phones.
- A purchased plan now takes priority over other access, with its end date shown.

**Engineering**

- First design mock-up of the new landing page, and a square app icon.

### 14 December: Payment confirmation and terms

<sub>4 commits</sub>

**Plans and payments**

- Payment confirmation now retries while Cashfree finalises a transaction, and supports Class 11 orders.
- Terms and refund policy updated for Class 11 and 12, with one class per plan.

**Improved**

- Terms now include a section on the accuracy of content and AI answers.

**Fixed**

- Bond lines in chemical structures now meet their atoms exactly.

### 13 December: Discount codes and small screens

<sub>18 commits</sub>

**Added**

- An "Open All" control in the Class 11 questions panel.

**Plans and payments**

- Discount codes, with a percentage off, an end date and the option to limit a code to one class or plan.
- Revenue reporting separated by class, with a dedicated payments section in the management area.

**Improved**

- Improved layouts for small phones, landscape tablets and short laptops.

**Fixed**

- Removed a session message that appeared briefly when switching class.

### 12 December: Class 11 launch

<sub>41 commits</sub>

**Added**

- Class 11 for Physics, Chemistry, Maths and English: notes, NCERT and Exemplar questions with answers, and the AI tutor.
- Switching between Class 11 and Class 12, with separate saved questions, statistics and reading position.
- NCERT back exercises beside the Class 11 notes.

**Plans and payments**

- Class 11 plans, sold separately from Class 12 and identified separately on each order.

**Improved**

- Reviewed 596 figures in the Class 11 notes and all 164 question figures, and corrected loose crops.
- Rechecked flagged Class 11 answers and recorded where the book's own key appears to be wrong.
- Question figures now follow the dark theme.

**Fixed**

- The chosen class now persists across tabs and after sign-in.

### 11 December: Class 11 preparation

<sub>27 commits</sub>

**Added**

- The remaining Class 11 Chemistry notes, completing all 48 chapters.
- 2,430 Class 11 textbook and Exemplar questions with worked answers.
- Class selection at sign-up, and chapters grouped by CBSE unit with marks.

**Plans and payments**

- Support for a separate paid period per class, with one shared free trial.

**Improved**

- Formula lists are stacked line by line, with prerequisites listed under "Keep Handy".

**Engineering**

- Release safeguards that kept Class 11 private until launch.

### 10 December: Class 11 notes

<sub>23 commits</sub>

**Added**

- Class 11 notes for Physics, Maths and English, and the first Chemistry unit.
- A profile page for teachers.

**Plans and payments**

- A total revenue figure in the management area.

**Improved**

- The test builder now states what is missing before a test can be sent.

**Engineering**

- Extended the notes pipeline to support more than one class.

### 9 December: Teacher Connect redesign

<sub>44 commits</sub>

**Added**

- A new teacher home with tests, students and batches, and a class code to share.
- A three-step test builder with a question picker organised by chapter and topic.
- Photo upload for complete answer sheets.

**Plans and payments**

- The free trial for new accounts changed from three days to one.

**Improved**

- Results are grouped by status and batch, and tables become cards on phones.
- Simplified the phone home page, with larger subject tiles.

**Fixed**

- Removed 23 English questions from chapters no longer in the syllabus.

### 8 December: Teacher Connect

<sub>21 commits</sub>

**Added**

- Teacher Connect: teachers create a class, set homework and classwork from board questions, and mark the work.
- Photo answers, live classwork, deadlines, batches and approval of join requests.
- Live notifications that arrive without a page reload.

**Improved**

- A one-row top bar and a clearer layout on phones.
- Poems are set as verse, and test setup follows clear steps.

**Engineering**

- Automatic recovery when a page is open during a release.
- Moved to a higher hosting tier, with request limits applied consistently.

### 7 December: Reading position across devices

<sub>3 commits</sub>

**Added**

- Reading position now carries over between devices.

**Improved**

- Panels can be resized on tablets.

**Fixed**

- Exercises now keep the questions of the topic they belong to.

### 6 December: Sign-up and contents

<sub>3 commits</sub>

**Improved**

- Exercises appear beneath their section in the contents.

**Fixed**

- Corrected referral codes entered during sign-up, and duplicate messages on a first visit.

### 3 December: Mobile refinements

<sub>5 commits</sub>

**Plans and payments**

- The plans window now scrolls as a single page on phones.

**Improved**

- Question options are listed line by line, and long formulas stay inside the card.

**Engineering**

- Built an internal demonstration environment.

### 2 December: Payment reliability and chemistry notes

<sub>21 commits</sub>

**Added**

- Branched chemical structures and complete reaction mechanisms in the Chemistry notes.

**Plans and payments**

- A payment and the access it buys are now recorded in a single step.
- Refunds remove exactly the period that was paid for.
- Each plan has one open order at a time, which prevents duplicate charges.
- Updated the wording of plans and trial terms.

**Improved**

- Practice shows accurate totals, with separate paging for each marks section.
- Improved voice input, search results and the use of width in the notes.

**Fixed**

- The home page scrolls correctly on phones while a subject is open.

**Engineering**

- An internal tool for reviewing every published question.

### 1 December: Statistics and formulas

<sub>6 commits</sub>

**Fixed**

- Statistics now show the correct daily question limit for each plan.
- Removed unnecessary scroll bars from short formulas.

**Engineering**

- Printable review sheets for NCERT and Exemplar questions.

## November 2026

416 commits

### 30 November: Past-question quality

<sub>14 commits</sub>

**Improved**

- Merged 518 repeated past questions into single cards that show how often each was asked.
- The AI tutor keeps to the section being read, remembers more of the conversation and retries failed replies.
- Limited pop-ups to one per visit.

**Fixed**

- Question crops now include figures printed below the text, and cut-off edges were repaired.

**Engineering**

- Documented every correction made to the past-question data.

### 29 November: Pricing update

<sub>16 commits</sub>

**Plans and payments**

- Reduced the plan that runs until the board exams from ₹199 to ₹169. The monthly plan stayed at ₹49.

**Improved**

- Merged a further 69 repeated past questions.
- Assertion–Reason options now match the wording of each year's paper.
- Restyled annotations.

**Engineering**

- Produced a complete architecture map of the system.

### 28 November: Free trial

<sub>23 commits</sub>

**Added**

- Ask AI on NCERT and Exemplar questions.
- Filters for saved questions by chapter, source and tag.

**Plans and payments**

- Introduced a three-day free trial of the full app for new accounts and existing accounts that had not paid.
- Settings show when a trial or plan ends.

**Improved**

- Added an explanation below each reaction in two organic chemistry chapters.
- Long chapters open progressively, and the contents list follows the reading position.

**Fixed**

- Corrected phone navigation, formula display in headings and returning to the last position.

### 27 November: Reader performance

<sub>4 commits</sub>

**Improved**

- Faster scrolling in formula-heavy chapters such as Integrals.

**Fixed**

- Corrected formula display, stacked options, menus and remembered tabs in the reader.

### 26 November: Hosting region

<sub>2 commits</sub>

**Engineering**

- Moved application servers to Mumbai, closer to students and the database.
- Reduced background activity.

### 25 November: Account handling

<sub>5 commits</sub>

**Improved**

- Clearer handling of account deletion and returning users.

**Engineering**

- Improvements to partner and account management.

### 24 November: Public chapter pages

<sub>13 commits</sub>

**Added**

- Public pages for every subject and chapter, with topics, board statistics and sample answers.

**Improved**

- Each account is active on one device at a time, and can move between devices without signing out.

**Fixed**

- Repaired formulas across NCERT and Exemplar answers, ending with no rendering errors.

**Engineering**

- Strengthened content protection, reduced build time and consolidated site addresses for search engines.

### 23 November: Feedback

<sub>10 commits</sub>

**Added**

- A permanent feedback button.

**Improved**

- The landing page now covers NCERT, Exemplar and every subject.
- Smoother scrolling in long notes.

**Fixed**

- Corrected pop-up sheets and badges on small phones.

**Engineering**

- Printable review sheets of past questions for each subject.

### 22 November: Questions tab refinements

<sub>16 commits</sub>

**Added**

- Saving, completion ticks and answerable MCQs for NCERT and Exemplar questions.
- Saved questions can be filtered by type, subject and tag.

**Improved**

- Renamed "PYQs" to "Questions" to reflect its wider content.
- Fitted every textbook figure to its drawing.

**Fixed**

- Prevented unwanted zoom when typing on phones.

### 21 November: NCERT and Exemplar questions

<sub>38 commits</sub>

**Added**

- 2,796 NCERT and Exemplar questions with answers. Where an answer differs from NCERT's key, both are shown.
- Drawn chemical structures and organic reactions in answers.

**Plans and payments**

- A partner programme with reduced student pricing, a partner dashboard, payouts and published terms.
- A field for referral and partner codes at checkout.
- The referral reward returned to ₹49 for every three paid sign-ups.
- Prevented duplicate charges for students who already hold the longer plan.

**Engineering**

- Completed a security and functionality review, and applied its recommendations.

### 20 November: Payments move to Cashfree

<sub>16 commits</sub>

**Added**

- Camera or upload choice when sending a photo to the AI tutor on phones.
- A statistics shortcut on the home page.

**Plans and payments**

- Migrated payments from Razorpay to Cashfree, covering orders, checkout, server-side verification and signed payment notifications.
- Payments made in a UPI app are now confirmed on returning to any page.
- Redesigned the plans window for phones and reduced how often it appears.
- Adjusted the referral reward to ₹39 for every three paid sign-ups.

### 19 November: English questions and payment receipt

<sub>13 commits</sub>

**Plans and payments**

- A thank-you page after payment on phones.

**Improved**

- Split English questions with internal choices into separate cards, each with its own marks, scheme and answer.
- Split a further 17 either/or questions in Physics and Maths.

**Engineering**

- Question counts are now generated from the data at every release.

### 18 November: Refer & Earn and plan upgrades

<sub>29 commits</sub>

**Plans and payments**

- Refer & Earn: ₹49 for every three referred students who buy a plan.
- Students on the monthly plan can upgrade by paying the difference.
- Monthly payments count towards the longer plan, and four monthly payments complete it.
- Access opens immediately after payment, and an unfinished order is reused instead of creating another.
- Free chapters are clearly labelled, with "Continue for Free" on every upgrade window.

**Improved**

- Faster navigation, with answers loaded only when opened.
- The landing page scales correctly on small laptops.

**Engineering**

- Anonymous visitor statistics.

### 17 November: Plans and payments

<sub>61 commits</sub>

**Added**

- Trace can be installed as an app on phones and computers.
- Notifications, and saving questions during a test.

**Plans and payments**

- Launched free and paid plans. The free plan includes two complete chapters in every subject.
- Integrated Dodo Payments as the first checkout provider.
- Replaced Dodo Payments with Razorpay Standard Checkout, supporting UPI, cards, net banking and wallets.
- Added payment notifications from Razorpay, so access opens even if the browser is closed after paying.
- Added an upgrade from the monthly plan that charges only the difference.
- Published the privacy policy, terms of use and refund policy.

**Improved**

- Repaired 109 Maths questions after a visual review, and rechecked topics in Chemistry, Physics and Maths.

**Fixed**

- Signing out now works reliably across the whole site.

### 16 November: Tests and annotations

<sub>8 commits</sub>

**Added**

- Timed board-pattern papers, chapter tests and MCQ drills, with self-marking and saved scores.
- Highlights, "Important" and "Doubt" marks, and personal notes.
- Answerable MCQs and saved questions with tags.
- Board marks on every chapter page.

**Improved**

- Dedicated layouts for phones and tablets.

**Fixed**

- Repaired clipped question images and standardised their print size.

### 15 November: Limited testing

<sub>3 commits</sub>

**Improved**

- Returned to invited testers while sign-up was refined.

**Fixed**

- Corrected a repeated details form during sign-up.

### 13 November: Past questions in every subject

<sub>58 commits</sub>

**Added**

- Past board questions for Physics (1,579), Maths (1,723) and English, with marking schemes and worked answers.
- Completion ticks on past questions, synchronised to the account.

**Improved**

- Compared every past answer with CBSE's marking scheme and rewrote those that disagreed.
- Grouped Chemistry chapters into Physical, Inorganic and Organic.
- Trialled a redesigned Practice page, then restored the earlier version.

**Engineering**

- Built a custom tool that converts complete CBSE papers into individual questions, handling two languages, scanned pages, tables, diagrams, internal choices and marking schemes.
- Added content protection and usage limits.

### 12 November: All four subjects and asktrace.app

<sub>31 commits</sub>

**Added**

- Class 12 notes for Physics (14 chapters), Maths (13) and English (19).
- One AI tutor across all subjects, available from the home page.
- Progress and Settings pages, with reading position, chats and highlights saved to the account.

**Improved**

- Figures open at a larger size, and exercises became question cards with solutions.
- Applied 490 verified corrections to Chemistry past questions.

**Engineering**

- Moved from Vercel and Render to Cloudflare, and launched asktrace.app.

### 11 November: Chemistry corrections

<sub>11 commits</sub>

**Improved**

- Corrected Chemistry question cards individually, across more than forty review batches.

### 10 November: Question clean-up

<sub>5 commits</sub>

**Improved**

- Separated either/or questions and cleaned the text of 224 cards.
- Reduced the size of question images.

**Fixed**

- Restored missing MCQ options.

### 9 November: Chapter insights

<sub>3 commits</sub>

**Added**

- Study insights for each chapter.

**Improved**

- Improved management pages on phones.

### 8 November: New design and sign-in

<sub>31 commits</sub>

**Added**

- The dark interface, with an introduction page.
- Google sign-in for invited testers.
- Voice input and streamed answers in the AI tutor.

**Improved**

- Verified all 66 Chemistry papers, including crops, marking schemes, text and chapters.
- Faster chat, pages and PDF loading.

**Engineering**

- Site icons, sitemap, link previews and a privacy page.

### 7 November: First complete notes

<sub>3 commits</sub>

**Added**

- Notes for every Class 12 Chemistry unit.
- Chemistry past questions with exact images and answers.
- First notes and past questions for Physics and Maths, and the first practice view.

### 5 November: Project start

<sub>3 commits</sub>

**Added**

- The project repository, database and first chapter reader.
- The first AI tutor answers, routed to the relevant chapter.
