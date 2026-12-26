# Changelog

All notable changes to [Trace](https://asktrace.app), newest first. This log covers the 667 commits made in the private code repository between 5 November and 27 December 2026. Related commits are described together, with their IDs in brackets beside each day.

## December 2026

251 commits

### 27 December: Landing page refinements and link previews

<sub>2 commits (1065014, 9bd3032)</sub>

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

<sub>5 commits (495f779, aa690c0, 25d4e47, d39da5e, db342b8)</sub>

**Improved**

- The landing page demo now presents the app automatically, with previous and next controls.
- Refined the headline, wording and buttons.

**Engineering**

- Separated study content from the application, so each can be released independently.
- Moved application builds to an automated pipeline.

### 25 December: New landing page

<sub>1 commit (22959e8)</sub>

**Added**

- A redesigned landing page that places the working app on the first screen, with real chapters to open and a self-running demo.

### 24 December: Question bank completeness

<sub>1 commit (08c10d4)</sub>

**Added**

- 354 NCERT and Exemplar questions that were missing from the question bank.

**Engineering**

- A publishing check that stops a release if question numbers from the book are missing.

### 20 December: Notes and saving

<sub>4 commits (c22af20, 5d073f3, 193615c, 368bc7b)</sub>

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

<sub>3 commits (5b85615, db9da57, ad577fa)</sub>

**Added**

- Whole-page zoom in the reader, by pinch, keyboard or on-screen controls.

**Improved**

- Quick Revision is nested in the contents, tables show maths at full size and integrals have one row each.

### 15 December: Account and reporting tools

<sub>19 commits (5173907, 1aa91fc, 827cb89, 5573d1b, 13b6bde, deda9c1, 18e2c5f, dcffc6e, fe54a5c, ba49b7d, e71047c, 4722c9d, d55865c, e0260e3, 17d04f2, 20cdeb0, d62fa27, 9dea2db, c07de29)</sub>

**Added**

- A read-only reporting connection for the owner, covering payments, subscriptions and sign-ups.

**Improved**

- Management pages adapted for phones.
- A purchased plan now takes priority over other access, with its end date shown.

**Engineering**

- First design mock-up of the new landing page, and a square app icon.

### 14 December: Payment confirmation and terms

<sub>4 commits (0b8c2fb, a1a54a5, e70ce5f, 2114237)</sub>

**Plans and payments**

- Payment confirmation now retries while Cashfree finalises a transaction, and supports Class 11 orders.
- Terms and refund policy updated for Class 11 and 12, with one class per plan.

**Improved**

- Terms now include a section on the accuracy of content and AI answers.

**Fixed**

- Bond lines in chemical structures now meet their atoms exactly.

### 13 December: Discount codes and small screens

<sub>18 commits (8dda9c1, b57c8e5, 95e9125, 3c9041a, 5d5d567, ec1c80e, 6d4f7fd, 33f2af2, ee5e3aa, b31f9ec, 2c07aa3, 7a30d81, 98ab3fc, d1bb005, 09161e2, d87e2ee, 6380d6c, 572bd35)</sub>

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

<sub>41 commits (4ba28f0, b8f119f, eec454c, 91ee55a, 203e83b, 0b486bc, 2ec144d, a11a91b, bc81759, 2b2168b, 6c99c0f, 259995b, 86b5663, 48f3b23, 2797b74, 15653d2, 4b8b59a, b8ac026, 6f670b3, 8694f5d, dfe7340, d4a3a8f, 0e08d22, da4e26b, d33456a, 5b4638e, f8b0736, 261bd66, 8ca4110, b820db0, 31cbe1a, b568839, 9c90d34, 1c6778c, fd027cc, 4fdd217, 9f8b2d4, 9f9cf82, 880d65e, 9d72a42, 2550ccd)</sub>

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

<sub>27 commits (d2025c3, 31d8577, cf69865, f9877de, d11a591, b9bda2d, 7b0f8d9, d8f6807, 86b1448, 355f7f3, 1437823, 9ce2444, 4d5ffc5, a482db5, 18bc7f9, cbe1c0a, 5d928d4, aa4e009, 426415b, a49a290, 65c5545, d3b655e, 5d63498, a37689c, 8a33d47, a0ae613, 3cda540)</sub>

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

<sub>23 commits (cba1ba5, 6c5a67e, 12fb895, e304112, 3c812e8, 3ceebe7, 0399248, 40e5b82, ccb8b40, 265a53b, bd8efce, f861f3e, e1cbecc, 99aa462, d9b7a67, 2710ae6, 6fe5c28, dd821f9, 44dbbe6, 8ffbc91, 10d23e4, eac4f75, c46823a)</sub>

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

<sub>44 commits (89a9b5a, 8bd75bd, 32ac5dc, 4d2ca4c, 8b60da5, f0d04ef, 5a14d05, bb4af82, 3a5a65c, 22184cf, 7e035f6, 0d6d0fa, bd5c3c6, 171720d, f4cb187, 7c5194b, f143e7c, 0c825b4, 283b428, f03ef30, 1d9a092, f7d6acd, d5ef6be, e8f72ea, 62c3b40, b466a4e, fcdab44, ae7e520, 1dc243f, 54192fc, dadd172, 96e600e, e915a89, b40b654, 8fa8949, ed81ec8, 5e43a86, 2b5f25d, e9ecbbe, f1e374d, 453ef80, 2dd35ed, 80cff9f, a08e1a0)</sub>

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

<sub>21 commits (b57d810, fcadb34, b1fbfe7, df00a2f, 937f00f, ea28275, 75721b5, 8e80e00, f365d0a, edb0d0b, e4b27b0, 838ee0c, 2de5178, 7a606ea, 8708f6e, d93c9fe, 42560b8, 0cad4d6, b94418e, aff9a12, 96a4791)</sub>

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

<sub>3 commits (ef518d7, b30e888, a846b6d)</sub>

**Added**

- Reading position now carries over between devices.

**Improved**

- Panels can be resized on tablets.

**Fixed**

- Exercises now keep the questions of the topic they belong to.

### 6 December: Sign-up and contents

<sub>3 commits (bf3fe59, 76f39aa, 512baca)</sub>

**Improved**

- Exercises appear beneath their section in the contents.

**Fixed**

- Corrected referral codes entered during sign-up, and duplicate messages on a first visit.

### 3 December: Mobile refinements

<sub>5 commits (531ed2d, bc4904c, b8b6a64, 038f282, 44d9afe)</sub>

**Plans and payments**

- The plans window now scrolls as a single page on phones.

**Improved**

- Question options are listed line by line, and long formulas stay inside the card.

**Engineering**

- Built an internal demonstration environment.

### 2 December: Payment reliability and chemistry notes

<sub>21 commits (cecba95, 25d872c, a142fd5, 30fc2fc, 294e40b, 0e353d2, ec3a588, 88b8b23, 3b223ec, 01a60df, 462085e, 659f108, bc117db, 14c9042, ad29b12, f1edc8d, 1f1017d, 767542a, 150e872, 4d51d9b, c0b9429)</sub>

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

<sub>6 commits (fbce292, c71aad1, 8d26d94, 05054b1, 147d95b, 491f135)</sub>

**Fixed**

- Statistics now show the correct daily question limit for each plan.
- Removed unnecessary scroll bars from short formulas.

**Engineering**

- Printable review sheets for NCERT and Exemplar questions.

## November 2026

416 commits

### 30 November: Past-question quality

<sub>14 commits (6b983bc, 83cc20b, bd9d990, f11f930, 28f0f25, f0e61fb, 06f9f86, 8bc3d05, 6dba932, 2409e14, 5ad0258, c68d6d8, eccfce3, 1c9acf7)</sub>

**Improved**

- Merged 518 repeated past questions into single cards that show how often each was asked.
- The AI tutor keeps to the section being read, remembers more of the conversation and retries failed replies.
- Limited pop-ups to one per visit.

**Fixed**

- Question crops now include figures printed below the text, and cut-off edges were repaired.

**Engineering**

- Documented every correction made to the past-question data.

### 29 November: Pricing update

<sub>16 commits (d0c387f, 97d05e5, c1407a0, c6119b2, c7acfbf, c58642e, 8b7c195, de7a69b, b46423d, 7f65957, 492ba04, e03ea22, f87a45b, e339568, f968d04, 47a2aad)</sub>

**Plans and payments**

- Reduced the plan that runs until the board exams from ₹199 to ₹169. The monthly plan stayed at ₹49.

**Improved**

- Merged a further 69 repeated past questions.
- Assertion–Reason options now match the wording of each year's paper.
- Restyled annotations.

**Engineering**

- Produced a complete architecture map of the system.

### 28 November: Free trial

<sub>23 commits (f0adc57, b0392e2, f47a44e, 703d314, 709637c, eddd376, a61270f, 9ec0d54, df24a48, f1cfaca, 687b6e2, c6e48ef, 20bfce3, b7a439d, 5102f14, 9721322, bfac60b, b7c742e, ac4943d, aa0fe2a, f9cd1ab, 7b9b9c3, e61291f)</sub>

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

<sub>4 commits (395930b, 9b73ca0, 210a880, 3d11558)</sub>

**Improved**

- Faster scrolling in formula-heavy chapters such as Integrals.

**Fixed**

- Corrected formula display, stacked options, menus and remembered tabs in the reader.

### 26 November: Hosting region

<sub>2 commits (e30ac07, 0d9cdc5)</sub>

**Engineering**

- Moved application servers to Mumbai, closer to students and the database.
- Reduced background activity.

### 25 November: Account handling

<sub>5 commits (d7ddc70, 11a89ec, 7f36557, fa42de2, 3235e3d)</sub>

**Improved**

- Clearer handling of account deletion and returning users.

**Engineering**

- Improvements to partner and account management.

### 24 November: Public chapter pages

<sub>13 commits (bc9b6fc, e2750e5, 5cfb0a0, 18116a1, 406a7f5, e1b3516, 8e7b048, c994e56, e2e5fa3, bb2182a, 0632352, 58f8f4c, 7e517af)</sub>

**Added**

- Public pages for every subject and chapter, with topics, board statistics and sample answers.

**Improved**

- Each account is active on one device at a time, and can move between devices without signing out.

**Fixed**

- Repaired formulas across NCERT and Exemplar answers, ending with no rendering errors.

**Engineering**

- Strengthened content protection, reduced build time and consolidated site addresses for search engines.

### 23 November: Feedback

<sub>10 commits (927b8cc, cfd90ff, a7b1a6b, 1ae2f2d, e4d74bf, 4507c0b, 39cb45e, 36049a5, f4efd14, 560a839)</sub>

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

<sub>16 commits (896bf6a, 282302e, 7adb5bf, afd43a4, f3f6166, 31c3295, 0622033, d0ec335, 8baa54f, fb22ce7, f0414b9, 3d2ac75, b1c784a, 5df4f64, ebc914e, cdc469d)</sub>

**Added**

- Saving, completion ticks and answerable MCQs for NCERT and Exemplar questions.
- Saved questions can be filtered by type, subject and tag.

**Improved**

- Renamed "PYQs" to "Questions" to reflect its wider content.
- Fitted every textbook figure to its drawing.

**Fixed**

- Prevented unwanted zoom when typing on phones.

### 21 November: NCERT and Exemplar questions

<sub>38 commits (e951e65, 5983ed0, 2c627e9, 3b3356a, 1e72520, 15793f5, 34a8593, e6200aa, 18ce518, 868aea3, 3abc33d, e31657e, 1dc791e, 1fb8e01, 0db61e4, 3561486, 0cee180, 1d3c6a8, fc2c9fc, 60f9a70, 4044ff5, d8faf7d, cc25a73, e98a266, 41a050c, c33364c, 8b084cb, 91386b9, c7258d0, 7f7d38c, e58a041, 7494974, 747abcf, e480228, 65aa9e3, a860e6a, b6beea6, 6f3b6e6)</sub>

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

<sub>16 commits (9fe2dbc, ada0dd4, fefe3a0, df84123, 4945f70, bcec03e, 5787ca1, 4666263, 7cfa90d, c8607c1, 3cf63da, 51dc351, 54e5434, c253358, e92c9bc, 3a72573)</sub>

**Added**

- Camera or upload choice when sending a photo to the AI tutor on phones.
- A statistics shortcut on the home page.

**Plans and payments**

- Migrated payments from Razorpay to Cashfree, covering orders, checkout, server-side verification and signed payment notifications.
- Payments made in a UPI app are now confirmed on returning to any page.
- Redesigned the plans window for phones and reduced how often it appears.
- Adjusted the referral reward to ₹39 for every three paid sign-ups.

### 19 November: English questions and payment receipt

<sub>13 commits (4a362c5, 8c84839, c62af9e, 6c3b6c4, ee2151e, e4715ed, 8b6a24f, 76242ad, 33d2e8f, 143e63b, bc2e9ff, b96a647, df4c2da)</sub>

**Plans and payments**

- A thank-you page after payment on phones.

**Improved**

- Split English questions with internal choices into separate cards, each with its own marks, scheme and answer.
- Split a further 17 either/or questions in Physics and Maths.

**Engineering**

- Question counts are now generated from the data at every release.

### 18 November: Refer & Earn and plan upgrades

<sub>29 commits (a1d73bc, 1faadac, 349948b, 7952664, b4d62d3, 9978edb, 69b6700, 867bd23, f35b951, ef19da1, bd50c9d, ac44203, 7d930f4, 939e801, 88da92c, 5ee2415, 2a64b76, 139e950, 9206649, e59e4e1, c6b4f4c, e1f3fb6, 03eb210, 09dc197, 6d8d887, 13bad6b, fa003b6, c8b7b4a, b22dd66)</sub>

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

<sub>61 commits (fd5400a, 462d1ee, 34c529e, 6665272, e8a991f, 8efa0c5, c3164d2, 6c06e50, 61f6610, 38940b1, f487dae, 1470fdf, a318061, 3c3abe4, cfd3064, 6417c30, 4c734fa, 8bb8511, 0bbcd99, 4425565, 7ee9738, fb0bec6, db0863e, fcf1363, 8fa19d7, e1afc24, 8015718, c9e0df3, 1434bc9, f90a890, 4a38739, c4c556b, 364f9f3, ed9c05e, 09c16ea, dfd4c1f, c313005, d9f842c, 61ac187, f4a5acf, 3c27721, 1eaf622, 13a52e8, 4f6ae80, 13390c9, ecff1ba, 12d35de, eb3f93e, f109309, 2c6769e, d4f1ba0, 8e1816d, 6f610e1, c7f619c, eaf60d5, 15cc81f, d21e0bd, f7e4809, 39ffaa7, 7f2b6b6, dc90d4e)</sub>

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

<sub>8 commits (e90d3bd, 30f6188, 2cadff9, e6c681f, 58aa82b, 54f85d0, 63f6cd8, 79cfb43)</sub>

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

<sub>3 commits (c420955, a94ce49, 096bbea)</sub>

**Improved**

- Returned to invited testers while sign-up was refined.

**Fixed**

- Corrected a repeated details form during sign-up.

### 13 November: Past questions in every subject

<sub>58 commits (5334f3a, 30f4bbe, 6fbe2b0, f6272a3, 8da7ddd, 4867b2b, 74835f8, 7dd5591, 0006d57, 2b95f7a, 9f52597, be1f225, cb4bef6, 38a6f7d, 3d4ecc2, f547b06, 4151fe3, 38c8bf0, b330feb, b652f0b, a9e1e88, ca5f2d8, d363f05, a735a08, 41beeec, f061a04, aee2ea9, 85b73b4, 5d478f5, 4a3059e, 8a91686, e29d996, 3186efa, 4dc979f, e731ae0, 38bea80, 8edda5f, bfb6a09, ee009ff, 9cced13, 82e86e8, ac8fe71, 7a3e218, a35dbf1, 24bf40d, 1f0bff6, bc1321f, 614716d, 454248d, 1d335cd, 7e69d61, 2f6cbf9, 3b9d6dd, 198d690, 67f1895, c8140b5, df44ab5, 02bcbfb)</sub>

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

<sub>31 commits (391b9a8, 24f99b8, 5e982bc, 4128a96, 52f43bf, 39b792d, 2ae6502, 87a3aae, 9791271, 7f094d7, c8372e6, 0ff1995, 58f4ac9, c54d7de, 2896f13, 8793990, c3a56e1, 670ec8e, 1a6756b, 186133f, 67e1562, d9d742f, ea75906, f16d422, ff4b62b, 6599ac2, ea452f2, f7ba1c3, 34182fa, ebf46b7, 9de3d10)</sub>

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

<sub>11 commits (ff6894d, 6af032a, 05e98b5, a405ad1, ea06a99, e4c9819, 461960a, b286c02, 925b109, 4448423, 84e1022)</sub>

**Improved**

- Corrected Chemistry question cards individually, across more than forty review batches.

### 10 November: Question clean-up

<sub>5 commits (b30a2a2, 2982c8d, f82bbbf, 5aa4c53, af45acb)</sub>

**Improved**

- Separated either/or questions and cleaned the text of 224 cards.
- Reduced the size of question images.

**Fixed**

- Restored missing MCQ options.

### 9 November: Chapter insights

<sub>3 commits (b7fba56, 8c38aa0, ccb8d92)</sub>

**Added**

- Study insights for each chapter.

**Improved**

- Improved management pages on phones.

### 8 November: New design and sign-in

<sub>31 commits (bad47ba, 0ac0b21, 316f549, 046e33a, c4b408f, dd12843, 1234807, 5f0aa6d, c7a524c, 81478fb, 5d50873, 1b3cfbc, 18cac70, ee8eb6d, 32368cb, 87722ed, 74b172a, f60a523, 1ae083b, 9a255d6, e628227, 3b690df, 11a027f, f0e5cff, 533a9eb, 794e69d, 7766b39, f348d67, 3ff754d, bdccaac, e89d3a9)</sub>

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

<sub>3 commits (b25acdf, 9ad8404, 0107152)</sub>

**Added**

- Notes for every Class 12 Chemistry unit.
- Chemistry past questions with exact images and answers.
- First notes and past questions for Physics and Maths, and the first practice view.

### 5 November: Project start

<sub>3 commits (c7ecc5f, 80e5288, 92be880)</sub>

**Added**

- The project repository, database and first chapter reader.
- The first AI tutor answers, routed to the relevant chapter.
