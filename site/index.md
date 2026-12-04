---
title: "DMARC setup to p=reject for small firms | Jeiperd"
description: "Staged DMARC rollout to p=reject for small firms and MSPs: sender inventory, SPF and DKIM fixes, a rollback at every step. Check your domain free."
url: "https://n01-dmarc-llave-en-mano.vercel.app/"
lang: "en"
updated: "2026-12-04"
---

## Why it costs money

- Business email compromise and funds-transfer fraud were 58% of the incidents in Coalition's 2026 claims report.
- Google, Yahoo and Microsoft require SPF, DKIM and DMARC from bulk senders and reject more non-compliant mail every year.
- Only 22.9% of the top 1.8 million domains enforce DMARC at quarantine or reject (EasyDMARC, vendor data). Small firms are the gap.

## Free check: can your domain be spoofed?

Reads only public DNS records (SPF, DMARC, DKIM) through Cloudflare's DNS-over-HTTPS. Nothing is scanned, sent or stored.

## How it works: in stages, with a way back

- `p=none`
Watch for 1–2 weeks: who sends as you?
- `SPF + DKIM`
Fix every legitimate sender
- `quarantine 25%`
A quarter of fakes go to spam
- `quarantine 100%`
All fakes go to spam
- `reject 25%`
Fakes start bouncing
- `p=reject`
Spoofing blocked

Each step only after 14 days with ≥98% of your legitimate mail aligned. Every step has a rollback, and nothing in your DNS changes without your written OK.

## What's included

- Inventory of every service that sends as your domain, from DMARC reports, not guesses
- SPF fixed (one record, ≤10 lookups) and DKIM on each legitimate sender
- The exact DNS record for every stage and its rollback
- A final before/after report; optional monthly monitoring

[DMARC monitoring after p=reject: US$49 a month](https://n01-dmarc-llave-en-mano.vercel.app/dmarc-monitoring/)

[Case study: the DMARC lab on fictional data](https://pp02-dmarc-lab.vercel.app/)

## Prices

**US$400**

Starter · 1 domain, up to 5 senders

**US$800**

Growth · up to 12 senders

**US$1,200**

Multi-domain

**US$49/mo**

Monitoring: reports, new-sender alerts, monthly report

Launch offer while I collect my first reviews: US$150–350 setup + US$49/month.

[Book 15 minutes](https://cal.com/viralclip-studio/15min)

## Questions

### Will my email stop working?

No: that's why it goes in stages. Each stage affects only part of the mail at first, and a rollback takes minutes.

### What do you need from me?

Access to your DNS (or someone who publishes records), and the list of tools that send email: CRM, invoicing, newsletters, website forms.

### How long does it take?

2 to 6 weeks, mostly waiting for reports between stages.

### Do you work with MSPs?

Yes, white-label, with per-domain pricing and your logo on the reports.

### How much does it cost to take one business domain from p=none to DMARC p=reject?

US$400 for the Starter plan, which covers one domain with up to 5 sending services. Growth covers up to 12 senders for US$800, and multi-domain setups are US$1,200.

### What happens if more than 5 tools send email as my domain, like a CRM, invoicing and newsletters?

You move to the Growth plan, US$800, which covers up to 12 senders. Every legitimate sender gets SPF and DKIM fixed before the policy is tightened.

### What exactly is included in a done-for-you DMARC to p=reject setup?

An inventory of every service that sends as your domain, built from DMARC reports, SPF fixed to one record with 10 or fewer lookups, DKIM on each legitimate sender, the exact DNS record and rollback for every stage, and a final before/after report.

### How much does DMARC monitoring cost after the domain reaches p=reject?

Monitoring is optional at US$49 per month. It includes report review, alerts when a new sender appears and a monthly report.

### When does the DMARC policy move from quarantine to reject?

Each step happens only after 14 days with at least 98% of your legitimate mail aligned. Nothing changes in your DNS without your written OK, and every step has a rollback.

### Does the free DMARC check scan my servers or store my domain?

No. It only reads your public SPF, DMARC and DKIM records through Cloudflare's DNS-over-HTTPS, and nothing is scanned, sent or stored.

### What is DMARC, in plain words, for a small business owner?

DMARC is a DNS record that tells receiving mail servers what to do with email that claims to come from your domain but fails authentication: deliver it, send it to spam or reject it. It also sends you reports on who is sending as you.

### What is the difference between SPF, DKIM and DMARC?

SPF lists the servers allowed to send for your domain, DKIM adds a cryptographic signature to each message, and DMARC checks that one of them matches the visible From domain and sets the policy for failures.

### Does DMARC p=none protect my domain from spoofing?

No. p=none only collects reports; spoofed mail is still delivered. It is the right first step to learn who sends as you, but protection starts at quarantine and reject.

### What is the difference between DMARC quarantine and reject?

With quarantine, receivers put failing mail in spam, so a fake can still be found and opened. With reject, they refuse it, so the fake never reaches the mailbox.

### What does pct=25 mean in a DMARC record?

It applies the policy to about a quarter of the failing messages, while the rest are treated one level softer. It lets each stage start small before going to 100%.

### What is DMARC alignment and why does 98% matter?

Alignment means the domain verified by SPF or DKIM matches the From domain people see. Each stage here waits until at least 98% of your legitimate mail is aligned for 14 days.

### Why does SPF have a limit of 10 DNS lookups?

The SPF standard caps the DNS lookups a receiver will do when checking a record at 10. Above that the check errors out and SPF fails, which is why the record is fixed to stay within the limit.

### Can my domain have two SPF records, one for Google and one for my CRM?

No. Two SPF records make the check fail with an error. All senders have to be merged into one SPF record, which is part of the fix.

### Why is +all in an SPF record dangerous?

+all tells receivers that any server in the world may send as your domain, which cancels the point of SPF. The free check flags it, along with duplicated SPF records.

### What are DMARC aggregate reports and who sends them?

They are daily XML files that large mailbox providers send to the address in your rua tag. They list which IPs sent mail as your domain and whether each passed SPF, DKIM and DMARC.

### Why build the sender inventory from DMARC reports instead of just asking us?

Because teams forget tools: an old form, a billing system or a newsletter account. Reports show who really sends as you, and any doubtful source is confirmed with you, never guessed.

### What is the first DNS record published in a DMARC project?

A monitoring record with p=none and an address for aggregate reports, published only after your written approval. For 7 to 14 days it changes nothing for your users while the data comes in.

### What happens if one of my tools cannot sign DKIM with my domain?

Fixing a third-party platform that cannot sign DKIM is not included, but it is flagged in the inventory so you can decide what to do with it before the policy is tightened.

### Will reaching p=reject make all my emails land in the inbox?

No. Inbox placement depends on each receiver, so no absolute deliverability is promised. DMARC proves your mail is really yours and blocks fakes that forge your domain.

### Does DMARC stop lookalike domains like my-company-billing.com?

No. DMARC protects your exact domain. Lookalike domains are registered by someone else and need other defenses, such as staff awareness and monitoring.

### How is a DMARC stage rolled back if something goes wrong?

By lowering the pct value or the policy, for example back to p=none. The exact rollback record is prepared in advance for every stage.

### Do I have to approve every DNS change during the project?

Yes. Nothing is published in your DNS without your written approval, at every stage.

### How fast do I need to publish the DNS records you send?

The statement of work asks for DNS access, or a person who publishes the records, within 2 business days. Slower approvals stretch the 2 to 6 week timeline.

### How is payment for the DMARC project split?

50% to start and 50% when the domain reaches p=reject or at week 6, whichever comes first. Payment is by card through Creem.

### Is there a launch discount on the DMARC service?

Yes. While the first reviews come in, the launch offer is US$150 to US$350 for setup plus US$49 per month.

### Who processes the payment and issues the invoice?

Creem, as merchant of record, runs the secure checkout and handles tax and invoices. Anything quoted separately is paid with a link sent with your quote.

### What counts as a sender or sending service in the DMARC plans?

Any tool that sends email as your domain: your Google or Microsoft mailboxes, CRM, invoicing, newsletters and website forms. Starter covers up to 5, Growth up to 12.

### Can you set up DKIM for Google Workspace and Microsoft 365?

Yes. DKIM is turned on for each legitimate sender, including mailbox providers like Google and Microsoft, before the policy is tightened.

### Will my newsletter or marketing tool still deliver after p=reject?

It should, because tools like Mailchimp are aligned with SPF or DKIM first. A sender that is not aligned would be rejected, which is why it is fixed before reject.

### What does each result of the free DMARC check mean?

Can be spoofed means DMARC is missing or too weak, partly protected means fakes are filtered but not refused yet, and well protected means the setup looks complete.

### My domain has p=quarantine; why does the free check say partly protected?

Because quarantine sends fakes to spam, where someone can still open them. The final step is p=reject, which refuses them outright.

### Why does the free check say no DKIM was found when I think I have it?

DKIM keys live under a selector name, and the free check only looks at common selectors. Your provider may use another name; the full review checks it.

### What is in the monthly DMARC monitoring report?

The policy in force, the percentage of legitimate mail aligned, spoofing messages blocked, new sources detected and incidents, with a plain-language summary and next steps.

### Why keep monitoring DMARC once the domain is at p=reject?

Because new tools get added: if a new CRM starts sending as you without being aligned, its mail is rejected. Monitoring alerts you when a new sender appears.

### Are my DMARC reports and sender list kept confidential?

Yes. They are stored outside public repositories and deleted 30 days after the engagement ends.

### Do you run active scans on my servers during the project?

No. Active scanning is not part of the service; the work uses your DMARC reports and public DNS records.

### What do I get at the end of the DMARC project?

A final report with the before and after of your domain, the records in place and the rollback for each, plus the option of monthly monitoring.

### Why do Google, Yahoo and Microsoft now require DMARC from senders?

They require SPF, DKIM and DMARC from bulk senders and reject more non-compliant mail every year, so authentication now affects whether your mail is accepted.

### Why is email spoofing a money problem for a small firm?

Fake invoices and payment-change requests sent from your own domain are hard to spot. Coalition's 2026 claims report put business email compromise and funds-transfer fraud at 58% of incidents.

### How many domains actually enforce DMARC?

Only 22.9% of the top 1.8 million domains enforce DMARC at quarantine or reject, according to EasyDMARC vendor data. Small firms are a big part of the gap.

### Which plan do I need if my company uses several email domains?

The Multi-domain plan, US$1,200, covers setups with more than one domain. Starter is for one domain with up to 5 senders.

### What does the DMARC onboarding form ask for?

Your domain, DNS provider, email provider, the tools that send email and a technical contact. The button opens an email with your answers for you to review and send; nothing goes to a server.

### Can I see the DMARC tooling before I hire you?

Yes. The case study uses the real tooling on fictional data: a law firm domain with 9 senders moving from p=none to p=reject in stages, with sender fixes and rollback.

### What does fo=1 mean in the first DMARC record?

It asks receivers that send failure reports to report a message when any check fails, not only when all fail, which helps spot broken senders early.

### Should domains that never send email also get a DMARC policy?

Yes, it is a common practice: a domain that sends no mail can publish a strict SPF and p=reject so nobody can use it for fakes. It is worth reviewing in a multi-domain setup.

### What does the sp tag do in a DMARC record?

It sets the policy for subdomains. Without it, subdomains follow the main policy, which matters if a tool sends from something like mail.yourdomain.com.

### What happens if less than 98% of my mail is aligned after 14 days?

The stage waits. The remaining senders are fixed and the 14-day count starts again before the policy moves forward.

### Does email forwarding break DMARC?

Forwarding often breaks SPF because the forwarder's server is not in your record, but a DKIM signature usually survives. That is why DKIM is set on every legitimate sender.

### Is there a one-page summary of the DMARC service I can share with my partner?

Yes. There is a one-page PDF summary in English and in Spanish, linked from the project page.

[Already a client? Onboarding form](https://n01-dmarc-llave-en-mano.vercel.app/alta/)

## Buy

Secure checkout by Creem (merchant of record: it handles tax and invoices). Items marked “50% deposit” are paid twice: when we start and on delivery. Anything quoted separately is paid with a link sent with your quote.

- [DMARC to p=reject · Starter · US$400](https://www.creem.io/payment/prod_78xolK7fctIq4YXyCFbczs)
- [DMARC to p=reject · Growth · US$800](https://www.creem.io/payment/prod_42LD7R78jrgNl4tWVvlPRR)
- [DMARC to p=reject · Multi-domain · US$1,200](https://www.creem.io/payment/prod_qLNMYRoPSJtfzf8JRU7WV)
- [DMARC monitoring · US$49/month](https://www.creem.io/payment/prod_1KPEQRpZU5YWEtc6FO6N5)
