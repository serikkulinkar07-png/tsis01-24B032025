# Reflection

## From first prompt to launch

Honestly, the hardest part of this project was starting it. At the beginning I did not fully understand what exactly had to be built, what the teacher expected to see in the repository, and in which order to do things. The task has many parts at once: a website in three languages, requirements, tests, an AI review, deployment, evidence and a presentation. So my first step was not code but understanding: I read the Submission Guide and the Lesson 14 slides together with the AI and turned them into a list of stages. After that every step became a separate exchange (`ai/exchange-01` … `exchange-08`), with the prompt and the full answer saved and screenshotted.

The work went from requirements and content (what is true about me and what is safe to publish) to design, the first version of the site, testing, an agentic review of the whole project and finally deployment. Deployment was delayed by an InfinityFree control panel outage (HL-01). I asked the teacher, followed his advice to log in to the control panel once, and on 5 December 2026 the site went live at https://inkar-serikkul.freepage.cc.

## What I verified

Most of the AI's mistakes were not broken code but misunderstandings: it filled gaps with guesses about me. I checked every fact on the site myself and corrected these:

- my previous school was written as "NSPMS"; the correct name is РФМШ (D-04);
- Programming Principles was described as "Python/C++", but I studied Java and C++ (D-03);
- the project card did not explain what problem our Smart Companion / Smart Truck Kit solved, so I gave the real facts: the problem, the solution, the result and my role (idea and design) (D-02).

I read the Kazakh and Russian texts and confirmed that they are correct. I checked that no phone number, address, grades or passwords got into the public repository, and I asked my teammates for permission before using our team photos. Some answers of the AI review were wrong for this project, and three of its findings were rejected with a reason (see `05_ai_review.md`).

On the live site I checked by hand that it opens over HTTPS, that KK / RU / EN switch correctly, that the phone layout and the menu work and that a wrong address shows our 404 page (T-33). A friend also passed a 10-question test on the site with 10/10 correct answers (T-32).

## Remaining limitations

- Free hosting adds its own browser check and cookie (HL-03), so automated tools cannot test the live site; the hosted checks were done manually.
- New subdomains can take time to work in every network (HL-02).
- Formal checkpoints with the teacher were not held; the consultations are recorded in `08_checkpoints.md` instead.
- The site is one static page without a contact form, on purpose.

## Next improvement

My main lesson is that working with AI starts with understanding the task myself and giving the AI exact facts; otherwise it fills the gaps with its own guesses. The next improvement I would make is to add more projects and photos from my studies at KBTU, and to run a Lighthouse check on the live site to measure speed and accessibility.
