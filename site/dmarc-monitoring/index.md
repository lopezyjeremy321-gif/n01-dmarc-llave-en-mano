---
title: "DMARC monitoring for small firms and MSPs | Jeiperd"
description: "Monthly DMARC monitoring for US$49: your DMARC reports read, an alert when a new sender appears and a plain-language report. Subscribe today."
url: "https://n01-dmarc-llave-en-mano.vercel.app/dmarc-monitoring/"
lang: "en"
updated: "2026-12-04"
---

## What's included

- Your DMARC aggregate reports, read and sorted by sender
- An alert when a new source starts sending email as your domain
- A monthly report in plain language, in English or Spanish

## What the monthly report shows

One page per domain, this month next to last month:

- The DMARC policy in force (p= and pct=)
- The share of your legitimate mail that is aligned
- How many spoofing messages were blocked
- New sources detected
- Incidents

Then three short parts: what happened, what we do next, and what we need from you.

## How it works

- It usually starts when the staged setup reaches p=reject: the same reports that guided the setup keep arriving every day.
- Nothing in your DNS changes without your written approval.
- Your DMARC reports and sender list are confidential and are kept out of public repositories.

[Not at p=reject yet? See the staged DMARC setup](https://n01-dmarc-llave-en-mano.vercel.app/)

[Free check of your domain's SPF, DKIM and DMARC](https://n01-dmarc-llave-en-mano.vercel.app/#diag)

## Price

**US$49/mo**

US$49 a month, paid by card through Creem (merchant of record: it handles tax and invoices).

[Subscribe with Creem](https://www.creem.io/payment/prod_1KPEQRpZU5YWEtc6FO6N5)

## Frequently asked questions

### How much does DMARC report monitoring cost per month for one business domain?

US$49 a month, paid by card through Creem. That covers reading your DMARC reports, alerts when a new sender appears and a monthly report.

### What do I actually receive every month with the US$49 DMARC monitoring plan?

A one-page report per domain that compares this month with last month: policy, aligned legitimate mail, blocked spoofing, new sources and incidents. It ends with what happened, next steps and what we need from you.

### Who reads my DMARC aggregate reports if I sign up for monitoring?

Jeremy López reads them and sorts every sending source by service, so you never have to open the XML files yourself.

### What is a DMARC aggregate report, in plain words?

It is a daily summary that big mailbox providers send to the address in your rua tag. It lists which servers sent mail using your domain, how many messages, and whether SPF and DKIM passed and aligned.

### Why can't I just read the DMARC XML reports in my inbox myself?

You can, but each report is raw XML with IP addresses instead of service names, and several providers send one every day. Monitoring turns them into a short list of senders and a plain-language summary.

### What is the rua tag in a DMARC record and why does monitoring need it?

The rua tag is the mailbox where receivers send aggregate reports. Without it nobody receives the data, so monitoring has nothing to read.

### What is the difference between DMARC aggregate reports and forensic reports?

Aggregate reports (rua) are daily counts per sending source. Forensic or failure reports (ruf) are copies of individual failing messages, and many large providers do not send them, so monitoring relies on aggregate data.

### What counts as a new sender in a DMARC monitoring alert?

Any server or service that starts sending email as your domain and did not appear in the inventory before. It could be a new tool your team added or someone trying to spoof you.

### What should I do when I get a new sender alert from DMARC monitoring?

Tell us whether you recognize the service. If it is yours, it needs SPF or DKIM set up for your domain; if not, it is probably spoofing and p=reject already blocks it.

### What happens if my team adds a new CRM while my domain is already at p=reject?

If the CRM is not set up with SPF or DKIM aligned to your domain, receivers will reject its email. Monitoring is meant to catch that new source early so it can be fixed.

### Can monitoring stop my invoices from bouncing after a new billing tool is added?

It cannot stop the bounce by itself, but the new sender alert shows the problem early. Then the tool gets DKIM or SPF for your domain, with your written approval for any DNS change.

### Will you change my DNS records during monitoring without asking?

No. Nothing in your DNS changes without your written approval, the same rule as in the setup project.

### Is DMARC monitoring useful if my domain is still at p=none?

It shows who sends as your domain, but at p=none spoofed mail is still delivered. The staged setup to p=reject is the step that blocks it; monitoring usually starts when that setup ends.

### When does DMARC monitoring usually start?

Usually when the staged setup reaches p=reject. The same daily reports that guided the setup keep arriving, and monitoring keeps reading them.

### What does the spoofing messages blocked number in the monthly report mean?

It counts messages that used your domain, failed DMARC and were sent to spam or rejected by receivers under your policy. It shows that someone tried and that the policy did its job.

### What does legitimate mail aligned mean in the DMARC monitoring report?

It is the share of mail from your own services that passes SPF or DKIM with your domain in the visible From address. If it drops, one of your tools has stopped authenticating correctly.

### Why would the aligned percentage drop from one month to the next?

Common reasons are a new tool sending without DKIM, a provider changing its sending servers, or a DKIM key that was removed. The report names the source so it can be checked.

### Does the monthly DMARC report show my current policy and pct value?

Yes. The first line of each report is the DMARC policy in force, with its p= and pct= values, next to last month's.

### Is the DMARC monitoring report written in English or Spanish?

Either one. The report template is bilingual and you choose the language.

### Can my IT person or MSP receive the monthly DMARC report too?

Yes, tell us who should receive it. The report also says what we need from you, so it helps to send it to whoever manages your DNS.

### Can an MSP resell DMARC monitoring under its own brand?

White-label work is offered to MSPs, with per-domain pricing and your logo on the reports. Book a 15-minute call to agree the details.

### How do I monitor DMARC for several domains or subdomains?

The US$49 plan has a checkout link for one subscription. For several domains, book a 15-minute call to agree the scope before you pay.

### Do I need to have done the DMARC setup with you to buy monitoring?

Monitoring is offered as the next step after the staged setup. If your domain reached p=reject another way, book a call first so the current reports and senders can be reviewed.

### Are my DMARC reports and sender list kept private during monitoring?

Yes. They are confidential, kept out of public repositories and deleted 30 days after the engagement ends.

### Do DMARC aggregate reports contain the content of my emails?

No. Aggregate reports contain counts, sending IP addresses, domains and authentication results, not the subject or body of your messages.

### Does DMARC monitoring read my mailbox or need my email password?

No. It works with the aggregate reports sent to your rua address, not with your users' mailboxes or passwords.

### Does DMARC monitoring scan my servers or network?

No. Monitoring reads the reports that receivers send about your domain; it does not run active scans on your systems.

### Can DMARC monitoring detect lookalike domains like yourcompany-billing.com?

No. DMARC reports only cover mail that uses your exact domain, so lookalike domains are outside what they show.

### Will DMARC monitoring improve my inbox placement or open rates?

Not directly. It keeps your own senders authenticated, which helps, but inbox placement depends on each receiver and on your content and reputation.

### How is DMARC monitoring paid and who issues the invoice?

By card through Creem, which acts as merchant of record and handles tax and invoices. The plan is billed monthly.

### Why do some mailbox providers not send DMARC reports at all?

Sending reports is optional for receivers. Large providers such as Google and Microsoft send them, but some smaller ones never do, so reports show most of your mail rather than every message.

### Can forwarded email show up as failures in my DMARC reports?

Yes. Forwarding often breaks SPF, and DKIM can break if the forwarder changes the message. The monthly review separates those cases from real spoofing before anyone worries.

### Why do I see servers from Google or Microsoft in my DMARC reports that I don't use?

Often it is forwarding, a shared platform, or someone spoofing your domain from that cloud. Monitoring checks each case against your sender inventory instead of guessing.

### What happens if a spoofing campaign targets my domain while I'm on monitoring?

At p=reject receivers already refuse those messages. It appears in the monthly report under spoofing blocked and incidents, with what happened in plain language.

### Does DMARC monitoring include fixing a broken SPF or DKIM setup?

The report says what needs fixing, who should do it and what we need from you. Any DNS change still needs your written approval before it is published.

### Why does SPF still need watching after my domain is at p=reject?

Every tool you add can push SPF over its 10-lookup limit or add a second SPF record, and both break authentication. Monthly reports show when legitimate mail starts failing.

### Can DMARC monitoring tell me if a DKIM key stopped working?

It shows when mail from one of your services stops passing DKIM, which is the visible sign of a removed or broken key. The report names the source.

### What does an incident mean in the monthly DMARC report?

Anything that affected your mail that month, such as a legitimate tool failing alignment or a spoofing spike, written in plain language with what was done.

### Is US$49 a month worth it for a small firm with few email tools?

That depends on how often your tools change. Firms that add CRMs, invoicing or newsletter tools during the year benefit most, because each one can start failing at p=reject.

### Do I still need DMARC monitoring if my email provider already has security filters?

Your provider's filters protect your inbox from incoming mail. DMARC monitoring looks at mail sent as your domain to everyone else, which those filters do not cover.

### Can I see an example of the DMARC tooling before I subscribe?

Yes. The DMARC lab case study shows the report reader working on fictional data, and the home page has a free check of your domain's public records.

### How do I check my domain's DMARC record before buying monitoring?

Use the free check on the home page. It reads your public SPF, DKIM and DMARC records through DNS over HTTPS and stores nothing.

### What do you need from me to start DMARC monitoring?

Your domain, the mailbox in your rua tag or permission to point it at a reports mailbox, and a contact who can approve DNS changes.

### Can monitoring help me answer my cyber insurer's email security questions?

The monthly reports document your DMARC policy and blocked spoofing over time, which you can share. Whether that satisfies a questionnaire depends on your insurer.

### What time zone and language do you work in for DMARC monitoring?

Jeremy López works from the Dominican Republic (UTC-4) in Spanish and English, by email and short scheduled calls.

### Does DMARC monitoring cover mail sent from my subdomains?

Reports include mail that uses your subdomains as well, and the sp tag sets their policy. Tell us which subdomains you use so they appear correctly in the inventory.

### What is the difference between DMARC monitoring and a one-time DMARC check?

A check is a snapshot of your public records today. Monitoring reads what actually happened to your mail every day and reports changes each month.

### Why do DMARC reports arrive from providers I never send email to?

Receivers report on all mail that claims your domain, including spoofed messages and mail your contacts forward. That is why the reports are useful for spotting abuse.

### Can I lower my policy back to p=none if monitoring finds a problem?

Yes. Lowering pct or the policy is the rollback, and it only happens with your written approval.

### How do I book a call about DMARC monitoring?

Use the 15-minute booking link on this page or write to jeremy@jeiperdservices.com.
