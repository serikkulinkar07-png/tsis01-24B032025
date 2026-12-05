# Supervision checkpoints

Honest record. The five formal checkpoints from Lesson 14 (requirements, design, prototype, quality, launch approval) **did not take place as separate approval meetings**. What did happen is listed below with evidence. The teacher is referred to as "course teacher"; his name is blurred in the screenshots because the repository is public.

| # | Date | Type | What happened | Evidence |
| --- | --- | --- | --- | --- |
| C-01 | 2–3 Dec 2026 | Consultation (Teams + office hours, in person) | After Bolt ran out of free tokens I asked the teacher for help in Teams (sent the "You're out of tokens" screenshot) and asked to come to his office hours; he agreed and sent his office-hours schedule. I then talked to him in person. | [checkpoint-consultation-1.png](evidence/checkpoint-consultation-1.png) |
| C-02 | 4 Dec 2026 | Question in Teams (hosting + design) | I reported the InfinityFree control panel outage (status screenshot attached), asked whether points would be lost if it is not fixed before the deadline, and asked for design advice. | [checkpoint-consultation-2.png](evidence/checkpoint-consultation-2.png), [checkpoint-consultation-3.png](evidence/checkpoint-consultation-3.png) |
| C-02 answer | 4–5 Dec 2026 | Teacher's reply in Teams | 4 Dec: the site will probably be fixed. 5 Dec: sent the InfinityFree help article "Help, I cannot connect to FTP", said it should work without paid plans and that other students are submitting. Design advice: not given yet. | [checkpoint-consultation-3.png](evidence/checkpoint-consultation-3.png) |

**What changed after C-02:** no temporary second host; deployment stays on InfinityFree. Next step from the article: log in to the hosting control panel once (this enables FTP for new accounts), then upload through the File Manager or an FTP client.

## 01 Requirements

No formal approval meeting. Requirements (T1) were written on 4 Dec 2026 after consultation C-01 and are in the public repository for review.

## 02 Design

No formal approval meeting. Design advice was requested in C-02; the teacher did not comment on the design before the deadline, so the design stayed as documented in `03_design.md`.

## 03 Prototype

No formal review. Consultation C-01 concerned the first (Bolt) prototype, which could not be continued.

**What the teacher said in C-01 (as I remember it):** he had recommended Bolt for the project, but since I kept running out of Bolt's free tokens, he does not mind me using Claude instead.

**What changed after C-01:**
- Switched the vibe-coding tool from Bolt to Claude (claude.ai) and started again from scratch, this time requirements → design → code.
- Abandoned Bolt code and documents are not reused.

## 04 Quality

No formal checkpoint. Quality was checked by the automated tests, the independent AI review and the manual test with a friend (`04_testing.md`).

## 05 Launch

No formal launch approval. Decision after the teacher's answer to C-02: I followed the FTP help article, logged in to the hosting control panel once, and uploaded `src/` with the File Manager. The site went live on 5 December 2026 and was checked over HTTPS in three languages on desktop and a phone (`06_deployment.md`, T-33).
