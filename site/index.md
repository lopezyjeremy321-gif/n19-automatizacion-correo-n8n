---
title: "Email automation with self-hosted n8n | Jeiperd"
description: "Email triage on Gmail or Microsoft 365 with an approval queue, Zapier or Make moved to self-hosted n8n and a hardened server. Book a 15-min call."
url: "https://n19-automatizacion-correo-n8n.vercel.app/email-automation/"
lang: "en"
updated: "2026-12-04"
---

## What the service includes

-

### 1 · Email triage

Each email is classified (sales, support, billing, spam, urgent, or “uncertain” for a person), key data extracted and a draft written citing your own FAQ.

-

### 2 · Approval queue

Every draft waits for Approve / Edit / Reject. Editing after approval needs approval again. Approvals are logged: who, when, exact text.

-

### 3 · Zapier/Make → n8n

Inventory with tasks per month, node-by-node equivalents, flows rebuilt and tested, a week in parallel and a rollback plan.

-

### 4 · Hardened server

Firewall, key-only SSH, non-root user, automatic security updates, fail2ban, HTTPS, encrypted off-server backups with a restore test.

-

### 5 · Monthly care

Patches, n8n updates tested in a lab first, a monthly restore test, error alerts and a short report. No “lifetime support”: n8n changes several times a year.

## The proof, with the weak numbers too

### PP16 · Email triage with human approval

- 115 of 115 send attempts without approval blocked; 0 sent; editing after approval also blocked.
- Estimated review time for 150 demo emails: 375 → ~64 minutes (published assumptions).
- Blind test, 30 new emails · offline classifier: 7 correct, 21 to a person, 2 wrong.
- Same blind test · Claude (claude-opus-5-5): 30 correct, 0 to a person, 0 wrong.

[Try the triage demo](https://pp16-triaje-correo.vercel.app/demo/) · [Code](https://github.com/lopezyjeremy321-gif/pp16-triaje-correo)

### PP19 · Zapier → self-hosted n8n

- 12/12 flows pass end to end on real n8n 3.4.1 with Postgres (webhook → approval → send).
- Logic of every step run with sample data: 13/13.
- Rejecting blocks the send; an error fires an alert.
- Server scripts (syntax + dry run on Ubuntu, nothing changed): 8/8.

[See the n8n case](https://pp19-zapier-a-n8n.vercel.app/) · [Code](https://github.com/lopezyjeremy321-gif/pp19-zapier-a-n8n)

Read this before the calculator: the offline classifier does not reach 90% on new emails; with Claude the blind test was 30/30, but those 30 emails were written by me and are clearer than real mail. The demo companies and their volumes are fictional. On your mailbox I measure a baseline and the real accuracy before switching anything on.

## Savings calculator

Two savings added up: hours of email triage, and the platform bill (Zapier/Make minus your own server). Minus what the service costs. Every number is editable; each one is labeled demo (fictional example), measured in demo, or assumption. Nothing is sent: the button opens an email with your numbers.

Hours freed per month—

Value of that time / month—

Platform saving / month—

Net / month after the care plan—

Setup pays back in—

——

**—**

## Prices

### Email triage

**US$500**

- 1 Gmail or Microsoft 365 mailbox, least-privilege access
- Categories, data extraction and drafts in your tone, citing your FAQ
- Approval queue with notice on Slack, Telegram or email
- Accuracy measured on your own emails before switching on

### n8n migration + hardening

**US$900**

- Inventory of your Zaps or Make scenarios, up to 12 flows rebuilt and tested
- Hardened VPS in your name (full checklist below)
- Encrypted off-server backups with a restore test
- One week running in parallel, with rollback

### Both

**US$1,500**

- Triage running on n8n on your own server
- Up to 2 mailboxes and 12 flows
- Every outbound flow behind the approval queue
- 30 days of fixes included, as in every package

### Monthly care

Essential **US$150**/month · Standard **US$250**/month · Complete **US$400**/month · [What each plan includes](https://n19-automatizacion-correo-n8n.vercel.app/docs/RETAINER.md)

Opening prices, to be validated with the first clients. Your server, backup storage and any AI API are in your name and paid directly to each provider.

[n8n migration + hardening: what is included and how the cutover works](https://n19-automatizacion-correo-n8n.vercel.app/n8n-migration/)

## Server hardening checklist

- Firewall: only 22, 80 and 443; n8n never exposed directly
- SSH with keys only, no root login
- Non-root user with sudo
- Automatic security updates
- fail2ban on SSH
- HTTPS with HSTS (Caddy)
- n8n pinned to a version, encryption key kept off the server
- Encrypted off-server backups (age) with a monthly restore test
- Human approval queue for every flow that sends to third parties
- Error alerts and a read-only audit script

[Full runbook](https://n19-automatizacion-correo-n8n.vercel.app/docs/RUNBOOK-ENDURECIMIENTO-VPS.md)

## The contract clause that never changes

No implemented flow sends, publishes or communicates anything to third parties without the explicit approval of an authorized person on your team. If an approved draft is edited, it needs approval again. I never approve on your behalf. Acceptance tests include trying to send without approval: it must be blocked.

### What I don't do

- Auto-replies that send without a person
- Host n8n for several clients on my server or resell access (n8n's Sustainable Use License)
- Keep credentials in repos, emails or chats
- Promise accuracy before measuring it on your own emails
- Promise that the server can't be breached or that you comply with any law
- “Lifetime support”

## Templates and documents

- [Contract template (mandatory human approval for sends)](https://n19-automatizacion-correo-n8n.vercel.app/docs/CONTRATO.md)
- [VPS hardening runbook and checklist](https://n19-automatizacion-correo-n8n.vercel.app/docs/RUNBOOK-ENDURECIMIENTO-VPS.md)
- [Data handling note](https://n19-automatizacion-correo-n8n.vercel.app/docs/NOTA-DE-DATOS.md)
- [Monthly care plans](https://n19-automatizacion-correo-n8n.vercel.app/docs/RETAINER.md)
- [Proposal template](https://n19-automatizacion-correo-n8n.vercel.app/docs/PROPUESTA-PLANTILLA.md)

## Questions

### Does it reply on its own?

No. It writes drafts; a person approves every send. That is in the code, in the tests and in the contract.

### Why not stay on Zapier or Make?

If your bill is low, stay: the calculator says so. Self-hosted n8n pays off with higher bills, more volume, or when you want the data on your own server.

### Which AI model does the triage use?

Your choice: Claude through the official API with your own key (30/30 on my blind test), or a local classifier that never sends email out but hands more emails to a person.

### Whose is the server?

Yours: the VPS, the backup storage and the keys are in your name. I work as a contractor with an account you can revoke.

### How much does email triage with human approval cost for one Gmail or Microsoft 365 mailbox?

US$500 for one mailbox, with categories, data extraction, drafts in your tone citing your FAQ, an approval queue with notice on Slack, Telegram or email, and accuracy measured on your own emails before switching on. It is paid as a US$250 deposit at the start and the rest on delivery.

### How much does it cost to move my Zapier or Make automations to self-hosted n8n?

US$900 covers the inventory of your Zaps or Make scenarios, up to 12 flows rebuilt and tested, a hardened VPS in your name, encrypted off-server backups with a restore test and one week running in parallel with rollback. Triage and migration together cost US$1,500.

### How much is monthly maintenance for a self-hosted n8n and email automation setup?

Essential is US$150/month, Standard US$250/month and Complete US$400/month. Your server, backup storage and any AI API are in your name and paid directly to each provider; all of these are opening prices.

### How accurate will the AI email classification be on my own inbox?

I don't promise a number before measuring it: on your mailbox I first measure a baseline and the real accuracy before switching anything on. In my blind test of 30 demo emails, Claude got 30 right, while the offline classifier got 7 right and sent 21 to a person.

### What happens if someone edits an email draft after it was approved?

It needs approval again. No flow sends anything to third parties without the explicit approval of an authorized person on your team, and the acceptance tests include trying to send without approval, which must be blocked.

### Are fixes included after the email automation goes live?

Yes, every package includes 30 days of fixes. After that, monthly care covers patches, n8n updates tested in a lab first, a monthly restore test, error alerts and a short report; there is no lifetime support.

### How long does it take to get email triage running after I sign?

The exact timeline goes in the written proposal and is counted in business days from when you hand over access. Before anything is switched on, a baseline and the accuracy are measured on your emails, so that step is part of the timeline.

### What permissions does the triage need on my Gmail account?

Minimal permissions: read and drafts. The send permission is used only by the outbound gate, and only after a person on your team approves the message.

### Does the email automation work with Microsoft 365 Outlook instead of Gmail?

Yes, the triage is set up on a Gmail or a Microsoft 365 mailbox, with the same minimal read and draft permissions in both cases.

### What do I need to provide before the setup can start?

Minimal-permission access to the mailbox, the server and backup storage accounts in your name, your knowledge base (FAQ, prices, policies), one week of sample emails and a person with authority to approve.

### Which categories does the AI sort my incoming emails into?

Sales, support, billing, spam and urgent. Anything that does not clearly fit is marked as uncertain and goes to a person instead of getting a draft.

### How do I find out there are reply drafts waiting for my approval?

The approval queue notifies you on Slack, Telegram or email, whichever you prefer. From there each draft is approved, edited or rejected.

### Is there a record of who approved each reply that went out?

Yes. The system stores who approved, when and the exact approved text. By default that log is kept for 12 months in the n8n database on your server, or for as long as you ask.

### What happens when I reject a draft in the approval queue?

Nothing goes out. Rejecting blocks the send, and that is checked in the acceptance tests together with the attempt to send without approval.

### Do internal alerts to my team on Slack also need approval?

Not necessarily. Internal alerts, for example to Slack or Telegram, can go out without approval if you list them in writing in the proposal; anything going to third parties always goes through the queue.

### Can I ask for a specific workflow to send without human approval?

Only with a written request naming that workflow, and I can decline. If you switch it off yourself, you take on the consequences of those sends under the contract.

### If I choose Claude for triage, does the text of my emails leave my server?

Yes: the email text is sent to Anthropic to classify it and write the draft, using your own account and key and under its data terms. If you do not want that, the local classifier keeps emails in, but hands more of them to a person.

### What size VPS do I need for self-hosted n8n and what does it cost?

A VPS with 2 vCPU and 4 GB usually covers fewer than 50,000 executions a month and usually costs about US$6 to 12 a month; it is checked against your real volume before deciding.

### I have more than 12 Zaps in Zapier, are they covered by the n8n migration package?

The published package covers up to 12 rebuilt and tested workflows. A larger scope would have to be agreed in the written proposal before starting.

### Can I cancel my Zapier or Make plan on the day of the migration?

Better not. Zapier or Make and n8n run side by side for 7 days, and you cancel your old plan only after accepting that the new workflows work.

### What happens if a workflow migrated to n8n fails during the parallel week?

The rollback plan kicks in: the original workflow is still running in Zapier or Make while the n8n one gets fixed, because nothing is switched off before acceptance.

### How do you check that each workflow rebuilt in n8n does the same as the original?

Each migrated workflow passes its own test with test data, based on an inventory with node-by-node equivalents. If the workflow sends anything to third parties, it must also show it does not send without approval.

### Why don't you host n8n for several clients on your own server?

Because of n8n's Sustainable Use License: it is used as each client's own instance for internal purposes, so I do not host or resell access to n8n.

### Why isn't n8n exposed directly to the internet on my server?

Because n8n listens only on Docker's internal network, with Caddy in front handling HTTPS and HSTS. The firewall only leaves ports 22, 80 and 443 open.

### What happens if I lose the n8n encryption key?

Without the n8n encryption key, the credentials stored in a backup cannot be decrypted. That is why one is generated per client and also kept outside the server.

### Who keeps the key to restore the encrypted backups?

You do. Backups are encrypted with age and the server only holds the public key; the client keeps the private key, for example in a password manager or on paper in a safe.

### How often is the n8n backup made and how long is it kept?

Every day the Postgres dump with the n8n data is encrypted and uploaded to external storage in your name, with 30 days of retention.

### How do I know my server backup can actually be restored?

Because it gets tested: on delivery day and then every month the latest backup is downloaded, decrypted, restored into a throwaway Postgres and the workflows are counted. A backup that was never restored does not count.

### Does n8n update itself to the newest version?

No. n8n runs on a pinned version and is updated on purpose: release notes are read, workflows are tested in a lab, a backup is taken first and the tests are repeated, never on a Friday.

### What is the difference between the Essential and Standard maintenance plans?

Standard updates n8n when needed instead of quarterly, includes a full report, rechecks triage accuracy on a new sample, includes 3 hours of changes instead of 1 and answers incidents in 1 business day instead of 2.

### What does the Complete maintenance plan add over Standard?

It raises change hours from 3 to 6 a month and covers 2 triaged mailboxes instead of 1. The rest, such as the monthly restore test and the 1 business day response, is the same.

### What is in the monthly automation maintenance report?

Emails processed, the share of drafts approved without changes, estimated time and errors. On Essential it is a short report, and on Standard and Complete it is the full one.

### How is my server checked every month to confirm it is still configured correctly?

With a read-only audit script that checks SSH without root or passwords, a firewall with only 22, 80 and 443, fail2ban, automatic updates, n8n not exposed and a backup from the last 26 hours.

### How do I cancel the monthly n8n maintenance plan?

With 30 days' notice. Months already started are not refunded, and the servers, accounts and keys stay yours.

### Do I get my deposit back if I cancel before the work starts?

Yes, you get back what you paid minus payment processor fees. Once work has started, the work done up to that day is charged.

### How do I pay for the service, and do I get an invoice?

Payment goes through Creem, which acts as merchant of record and handles taxes and invoices. Anything marked 50% deposit is paid in two parts: at the start and on delivery.

### What gets measured in the baseline before email triage is switched on?

Using one week of real emails, it measures how many emails arrive and how much time they take to handle today. That gives a later comparison with your own data instead of assumptions.

### What happens if I am not happy with the accuracy measured on my emails?

The triage is not switched on. I report accuracy on a sample the system had not seen, split into correct, handed to a person and error, and it only goes live if you accept that figure.

### Are the savings calculator figures part of what I am buying?

No. They are estimates built on assumptions you can change, each marked as demo, measured in demo or assumption. What is agreed gets measured on your emails in the baseline.

### What does the calculator say if I only want the migration and my Zapier bill is around 40 dollars?

That it does not pay off: migration alone, with a US$40 bill and US$150 maintenance, comes out negative, and the calculator shows exactly that.

### How much review time does triage save compared with answering each email by hand?

In the demo with 150 fictional emails, estimated review time dropped from 375 to about 64 minutes using published assumptions. It is an estimate, not a client measurement; your inbox gets measured separately.

### Do the AI-written drafts use my own prices and policies?

Yes, they are written in your tone and cite your knowledge base: FAQ, prices and policies. You decide and approve the final content.

### Do you keep a copy of my emails on your computer?

No, emails stay in your Gmail or Microsoft 365. The only exception is an anonymized sample, with no names, phone numbers or addresses, used to measure accuracy, which is deleted after acceptance and confirmed in writing.

### Where are the passwords and credentials for my services stored?

In the n8n credential manager, encrypted with your key, or in your password manager. Never in repositories, emails or chats.

### What happens to my access and data when the contract ends?

I revoke my access, hand over the documentation of each workflow and where the backups are, the private restore key stays only with you, and I confirm in writing that any data I held was deleted.

### What do you do if you detect unauthorized access to my n8n server?

I notify you within 24 hours with whatever is known at that point.

### Does hardening the VPS make my server impossible to hack?

No. Hardening reduces known risks, but it does not make a server invulnerable or replace a formal security audit.

### Does this service help with my company's data protection rules?

You get a data handling note stating what is stored, where, for how long and who can access it, but the service does not ensure compliance with any rule. This is not legal advice; decide with your advisor.

### Who owns the n8n workflows you build for my company?

You do, once paid. My generic tools, such as scripts and templates, stay mine and are published under the MIT license.

### Can I see a demo of the email triage before buying?

Yes: the public PP16 demo shows triage with human approval and PP19 shows the Zapier to n8n move. They use fictional companies and emails, not real clients.

## Buy

Secure checkout by Creem (merchant of record: it handles tax and invoices). Items marked “50% deposit” are paid twice: when we start and on delivery. Anything quoted separately is paid with a link sent with your quote.

- [Email triage setup · 50% deposit · US$250](https://www.creem.io/payment/prod_3pMacOFu6Uss7vjpxfHbp4)
- [n8n migration + hardening · 50% deposit · US$450](https://www.creem.io/payment/prod_29ESH2kPaEqgwtC03yRJjt)
- [Email triage + n8n migration · 50% deposit · US$750](https://www.creem.io/payment/prod_3OcaCwbHO8GPVUobmFH8Su)
- [Automation maintenance · Essential · US$150/month](https://www.creem.io/payment/prod_77VvyAT888WZAEWfHRKd3u)
- [Automation maintenance · Standard · US$250/month](https://www.creem.io/payment/prod_4hAcGxDVDYhZ7DJOfRatVs)
- [Automation maintenance · Complete · US$400/month](https://www.creem.io/payment/prod_3EjfNhR08A8kGhk2xgNT5N)

## Contact

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Book 15 minutes](https://cal.com/viralclip-studio/15min)
