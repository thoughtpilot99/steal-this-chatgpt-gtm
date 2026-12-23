# Steal This GTM for ChatGPT

**Steal any GTM play you see. ChatGPT runs it for your company.**

By Alex Vacca and [Frontal](https://frontal.so). The ChatGPT edition of [Steal This GTM](https://stealthisgtm.com).

You have saved hundreds of LinkedIn strategies. How many have you actually run?

Screenshot any post, ad, landing page or playbook into ChatGPT and say **"Run this post"**. It turns it into a plan for your company. Then hand ChatGPT the 12 GTM jobs that do the work: call prep, replies, lead lists, competitor teardowns, CRM cleanup and more.

No code. No terminal. Set up in about 5 minutes.

---

## Set it up (5 minutes)

1. **Get the files.** Click the green **Code** button on this page, then **Download ZIP**, and unzip it. (Or clone it: `git clone` this repo.)
2. **Create a Project in ChatGPT.** In the sidebar, click **Projects**, then **New project**, and call it "GTM".
3. **Paste the instructions.** Open the Project, click the three dots, choose **Project settings**, and paste the text from [`setup/project-instructions.md`](setup/project-instructions.md) into **Instructions**.
4. **Fill in your company.** Open [`knowledge/my-company.md`](knowledge/my-company.md) and fill it in, or paste your website link into the Project and say *"Fill in my-company.md from my website. Ask me what you cannot find."*
5. **Upload 4 files** from the `knowledge` folder to the Project: `my-company.md`, `frontal-playbook.md`, `jobs.md` and `run-this-post.md`.
6. **Connect your apps (optional).** In ChatGPT's settings, connect your calendar, email and CRM if you want jobs 01, 02, 03, 10 and 11 to read them.

Now try it: drop a screenshot of a LinkedIn post into the Project and say **"Run this post"**.

Rather have one link to share with your team? [Build it as a custom GPT](setup/custom-gpt.md).

---

## Run this post

| You share | You get back |
|---|---|
| A LinkedIn strategy post | A 7-day plan for your company, with the first 3 tasks done |
| A competitor's ad | What it really says, and 3 ads that answer it |
| A landing page | Your page rewritten with the same structure |
| A sales playbook or framework | Your version, filled in for your buyers |
| A cold email or message | Why it works, and 3 versions for your list |

[How it works](run-this-post/README.md)

## The 12 jobs

Say the job number or name in your Project, for example **"Job 01"** or **"call prep"**.

| # | Job | You get |
|---|---|---|
| 01 | [Prep tomorrow's calls](jobs/01-call-prep.md) | One page per call: who, why now, 3 questions |
| 02 | [Sort replies and draft answers](jobs/02-sort-replies.md) | Replies sorted, answers saved as drafts |
| 03 | [Turn a call into follow-up](jobs/03-call-to-follow-up.md) | The follow-up email and CRM updates |
| 04 | [Build a lead list from public sites](jobs/04-lead-list.md) | Matching companies, scored, with sources |
| 05 | [Find podcasts and events](jobs/05-podcasts-and-events.md) | Where your buyers listen, and 5 pitches |
| 06 | [Competitor ad swipe file](jobs/06-competitor-ads.md) | Their LinkedIn and Google ads, and the gap |
| 07 | [Competitor teardown](jobs/07-competitor-teardown.md) | A battlecard per competitor |
| 08 | [Check your website](jobs/08-website-check.md) | What a buyer misses, and 5 fixes |
| 09 | [Sign up as a new customer](jobs/09-signup-check.md) | Every place a new customer gets stuck |
| 10 | [Clean the CRM](jobs/10-crm-cleanup.md) | Duplicates, gaps and dead deals to fix |
| 11 | [Monday pipeline report](jobs/11-pipeline-report.md) | One screen: what moved and what to do |
| 12 | [One post, five formats](jobs/12-one-post-five-formats.md) | Newsletter, email, hooks, carousel, script |

Want any of them every week? [Make it a scheduled task](scheduled/README.md).

## ChatGPT can use your computer now

ChatGPT's computer control (Skydive) lets it click and type in the apps on your own computer. Each job says what it adds there, such as making approved CRM updates or checking your site at phone size. **Every job also works without it**, in ChatGPT's normal mode.

Skydive is limited to some paid plans and may not be available where you are. Check ChatGPT's settings to see if you have it.

## What ChatGPT will never do

- Send, post, reply, delete or change anything without your clear yes. Emails are saved as drafts.
- Log in to LinkedIn or automate it. LinkedIn does not allow it.
- Make up a fact, customer, number or quote. Every fact gets a source link.
- Spend money or enter payment details.

These rules are in the Project instructions, so they apply to every job. Still read what it gives you before you use it.

## What you need

- A paid ChatGPT plan for Projects, connected apps and scheduled tasks. "Run this post" and most jobs work on any plan that can browse the web and read images.
- Nothing else: no API keys and no code.

---

## Want this built around your company?

The prompts are free. Knowing which jobs to hand over first, and wiring them into your tools, is the hard part. That is what we do at Frontal for 300+ B2B companies.

**[Book 30 minutes with my team](https://book.frontal.so/)**: show us your pipeline, your tools and what you have tried, and we will tell you the first jobs we would hand to AI for your team.

Alex Vacca, Founder and CEO of Frontal. [X](https://x.com/itsalexvacca) · [LinkedIn](https://www.linkedin.com/in/alex-vacca) · [More free GTM plays](https://stealthisgtm.com)

---

## For contributors

The files in `knowledge/jobs.md` and `knowledge/run-this-post.md` are built from the `jobs/` and `run-this-post/` folders. Edit those folders, then run `python tools/build.py`, which also checks the files.

MIT licensed.
