---
title: "Zapier and Make to n8n migration | Jeiperd"
description: "Up to 12 Zaps or Make scenarios rebuilt on self-hosted n8n, a hardened server in your name and a week in parallel. US$900. Book a 15-min call."
url: "https://n19-automatizacion-correo-n8n.vercel.app/n8n-migration/"
lang: "en"
updated: "2026-12-04"
---

## What's included

- Inventory of your Zaps or Make scenarios; up to 12 flows rebuilt in n8n and tested
- A VPS in your name, hardened with the checklist below
- Encrypted off-server backups with a restore test on delivery day
- One week running in parallel with Zapier or Make, with rollback
- 30 days of fixes included
- Every flow that sends to third parties goes through a human approval queue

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

[Full hardening runbook](https://n19-automatizacion-correo-n8n.vercel.app/docs/RUNBOOK-ENDURECIMIENTO-VPS.md)

## How the cutover and acceptance work

- Zapier or Make stays active for 7 days while n8n runs alongside. If a flow fails, it is switched off in n8n and the Zap is turned back on.
- Each migrated flow passes its test with test data, and each flow that sends something to third parties proves it does not send without approval.
- The read-only audit script shows OK on every control and a restore of the encrypted backup is completed.
- You cancel your old plan only after you accept.

## What you provide

- The server provider account and the backup storage, in your name and with your payment method.
- A domain or subdomain pointing to the server; you or your DNS provider make that change.
- The private key for the encrypted backups stays with you; the server only gets the public key.
- A contact person with authority to approve.

## Tested before selling it

In the public PP19 project, 12 of 12 flows pass end to end on n8n 3.4.1 with Postgres (webhook, approval, send), and 8 of 8 hardening and backup script checks pass in simulation.

[See the PP19 case](https://pp19-zapier-a-n8n.vercel.app/)

## Prices

US$900 fixed price: 50% (US$450) to start and 50% on acceptance. The server and backup storage are in your name and you pay each provider directly.

After delivery, monthly care is optional, from US$150 a month, and covers patches, monthly restore tests and n8n updates tested in a lab. [What each plan includes](https://n19-automatizacion-correo-n8n.vercel.app/docs/RETAINER.md)

Migration alone with a low Zapier or Make bill may not pay off. The calculator on the main page says when it doesn't: [Email automation and savings calculator](https://n19-automatizacion-correo-n8n.vercel.app/email-automation/#calculadora)

### Not included

- Hosting n8n for several clients on my server or reselling access (n8n's Sustainable Use License)
- Promising that the server can't be breached or that you comply with any law
- “Lifetime support”
- New migrations after delivery: they are quoted separately

## Contact

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Book 15 minutes](https://cal.com/viralclip-studio/15min)

## Frequently asked questions

### What does the n8n migration + hardening package include?

An inventory of your Zaps or Make scenarios, up to 12 flows rebuilt in n8n and tested, a hardened VPS in your name, encrypted off-server backups with a restore test and one week in parallel with rollback.

### Why is the n8n migration checkout US$450 if the package costs US$900?

The US$450 link is the 50% deposit to start. The other 50% is paid on acceptance, after the flows, the server audit and the restore test pass.

### Does the US$900 include the server and backup storage?

No. The VPS and the backup storage are in your name and you pay each provider directly. The price covers the migration and hardening work.

### Which Ubuntu version does the hardening runbook target?

A VPS running Ubuntu 22.04 or 24.04, contracted in the client's name.

### How do you make sure I don't get locked out of my server while hardening SSH?

The provider's web console stays open during the work, and before closing the session a second one is opened to confirm the new user can log in with its key.

### What changes in SSH when the server is hardened?

Root can no longer log in over SSH, passwords are turned off so only keys work, login attempts are limited to 3, and a non-root user with sudo is created.

### Which ports stay open on a hardened n8n server?

Only 22, 80 and 443. n8n's own port is not published; it listens only on Docker's internal network behind the HTTPS proxy.

### Can SSH be restricted to my office IP addresses?

Yes, as an option, if your team's IP addresses are fixed.

### What does fail2ban do on an n8n server?

It blocks IP addresses that fail SSH logins repeatedly. The runbook sets the sshd jail to 5 attempts and a one-hour ban.

### Do security updates install themselves on the server?

Yes, security patches install automatically with unattended-upgrades, and reboots happen in a window agreed with you.

### Why is n8n pinned to a fixed version instead of latest?

So an update never arrives by surprise and breaks a flow. n8n is updated on purpose: read the release notes, test in a lab, back up, update and test again.

### Why is n8n never updated on a Friday?

Because if something breaks, nobody wants to find out over the weekend. The runbook rules it out.

### How is HTTPS set up in front of self-hosted n8n?

Caddy sits in front of n8n with automatic HTTPS and security headers such as HSTS, nosniff and Referrer-Policy, and plain HTTP redirects to HTTPS.

### Which n8n settings are changed for security?

Secure cookies on, access to environment variables from nodes blocked, diagnostics off and execution history set to expire after 14 days.

### Why does n8n use Postgres instead of the default database?

The setup from PP19 runs n8n with Postgres on the internal network only, with a long password kept in a protected .env file outside any repository.

### Who owns the n8n owner account after the migration?

You do. The owner account is in your name with a long password and 2FA. I get my own account that you can revoke.

### Where are my Gmail, Microsoft 365 or CRM credentials stored in n8n?

Only in n8n's credentials manager, with the minimum permissions each service needs. Never in repositories, emails or chats.

### How are the n8n backups encrypted?

A daily job dumps Postgres and the n8n data, encrypts it with age using a public key and uploads it with rclone to off-server storage. Backups are kept 30 days.

### Where should the off-server backups be stored?

In storage in your name, for example an S3-compatible bucket or Backblaze B2, with a credential limited to that bucket.

### How does the restore test on delivery day work?

The latest backup is downloaded, decrypted with your private key, restored into a throwaway Postgres and the flows are counted. The date and result go in the delivery report.

### Why must I keep the age private key and not the server?

If the server is compromised, an attacker who finds the backups still can't read them. Only you can decrypt them, so keep the key in a password manager or on paper in a safe.

### What does the read-only audit script check on the server?

SSH without root, SSH without passwords, the firewall on, only ports 22, 80 and 443, fail2ban, automatic updates, n8n not exposed directly and a backup from the last 26 hours.

### What is in the delivery report of the n8n migration?

The audit script output, the date of the restore test, the list of flows and who approves each one, and where each secret is kept, without the secret itself.

### How does the human approval queue work in n8n flows?

Every flow that sends something outside your organization passes through a Wait node; a person approves or rejects from a notice on Slack, Telegram or internal email.

### How do you test that a flow does not send without approval?

Three checks: run the flow without approving and nothing goes out, reject and nothing goes out, approve and it goes out once.

### Can internal alerts skip the approval queue?

Yes, if you list them in writing in the proposal, for example an alert to your own team on Slack or Telegram. Anything going to third parties always needs approval.

### How will I know if an n8n flow fails after the migration?

An error alert flow (Error Trigger to an internal notice) is set up and tested by causing a failure on purpose.

### What do I need to give you before the n8n migration starts?

A signed contract, a VPS and backup storage in your name, a domain or subdomain pointing to the server, and a contact person with authority to approve.

### Who changes the DNS to point my subdomain to the n8n server?

You or your DNS provider. I don't change your DNS.

### What SSH key is used for my server?

A new ed25519 key created just for your project. The private key never leaves the work machine.

### Do my Zaps keep running during the migration?

Yes. Zapier or Make stays active during the 7-day parallel run, and you only cancel it after you accept the new setup.

### Are fixes included after the migration is delivered?

Yes, 30 days of fixes are included, as in every package.

### What happens after the 30 days of fixes?

You can run the server yourself with the runbook, or take an optional monthly care plan from US$150 a month with patches, monthly restore tests and tested n8n updates.

### Can I buy the n8n migration without the email triage?

Yes. The migration + hardening is sold on its own for US$900; triage alone is US$500 and both together are US$1,500.

### Is the n8n migration a good deal if my Zapier bill is small?

Often not on its own. The calculator on the main page separates platform savings from triage time and says when the migration alone does not pay for a care plan.

### What is n8n's Sustainable Use License and how does it affect me?

It is n8n's license for self-hosting. Because of it, I don't host n8n for several clients on my own server or resell access; each client runs n8n on its own server.

### Has the hardening been tested?

In the public PP19 project, 8 of 8 checks of the hardening and backup scripts pass in simulation, and 12 of 12 flows pass end to end on n8n 3.4.1 with Postgres.

### Does a hardened VPS replace a security audit?

No. Hardening reduces known risks; it is not a formal security audit and does not ensure compliance with any standard.

### Can you migrate Make scenarios as well as Zapier Zaps?

Yes. The inventory covers your Zaps or Make scenarios, and each one is rebuilt in n8n and tested.

### Is a migrated n8n flow a copy of the Zap or a rebuild?

A rebuild: each flow is recreated with n8n nodes and must pass its own test with test data before acceptance.

### Why use Docker for self-hosted n8n?

It keeps n8n, Postgres and the proxy separate, makes the version easy to pin and lets the database stay on an internal network with no public port.

### What happens to the n8n encryption key during the migration?

A key is generated for you and stored outside the server as well, because without it the credentials in a backup can't be decrypted.

### Can my developers keep working on the n8n flows after delivery?

Yes. The server and n8n are yours; your team can use its own accounts. Keep the approval queue on every flow that sends to third parties.

### How long is the n8n execution history kept on my server?

14 days, so the database doesn't grow without limit and old data with personal details doesn't pile up.

### Can the hardening be done on a server I already run n8n on?

The runbook is written for a VPS in your name prepared for this project. If you already have one, mention it before ordering so we can check it fits.

### How do I pay the deposit for the n8n migration?

With the Creem link on the page. Creem is the merchant of record and handles tax and invoices.

### Do you need my Zapier or Make password for the inventory?

Access is shared in a safe way agreed in the contract, never by email or chat, and credentials are never stored in repositories or messages.

### Who is the n8n migration service for?

Small companies that pay Zapier or Make for forms, CRM updates and notices and want those automations on their own server, with a human approval step before anything is sent out.

### How long does the n8n migration take?

It depends on how many flows you have, up to 12. After the build there is one week running in parallel before acceptance, so plan for that week on top of the build time.

### What is the rollback plan if n8n doesn't work out?

During the parallel week, any failing flow is switched off in n8n and its Zap is turned back on. Your old plan stays active until you accept.
