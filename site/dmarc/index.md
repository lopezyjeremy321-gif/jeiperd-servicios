---
title: "DMARC setup to p=reject for small businesses | Jeiperd"
description: "Every legitimate sender found and fixed, then a staged move to p=reject with a rollback at each step. From $400 setup plus monitoring. Book 15 minutes."
url: "https://jeiperd-servicios.vercel.app/dmarc/"
lang: "en"
updated: "2026-12-08"
---

# DMARC setup to p=reject without losing legitimate email

Stop people sending email in your name. Every legitimate sender found and fixed first.

[See the live demo](https://pp02-dmarc-lab.vercel.app)[Source code](https://github.com/lopezyjeremy321-gif/pp02-dmarc-lab)[Full service page, with case studies and FAQ](https://n01-dmarc-llave-en-mano.vercel.app/)

$400

from · setup · then monitoring

Timeline: 2–6 weeks (staged on purpose)
[Book 15 min](https://cal.com/viralclip-studio/15min)

## Why it matters

Since 2024, Google and Yahoo require SPF, DKIM and DMARC from bulk senders; domains left at p=none can still be spoofed for fake invoices. [Source](https://support.google.com/a/answer/81126)

## What is included

- Read your DMARC aggregate reports and list every service that sends as you
- Fix SPF and DKIM for each legitimate sender
- Staged plan: quarantine 25% → 100% → reject, with the exact DNS record for each step
- Rollback plan at every stage
- Monthly report: new senders, spoofing attempts, alignment rate

## How it works

- Turn on reports (one DNS record) and read 1–2 weeks of data
- Fix the senders that would break
- Tighten the policy in stages, only when the data says it is safe
- Monthly monitoring

## Questions

### Will my email stop working?

Not if it is done in stages. Each step only goes ahead when at least 98% of legitimate mail is aligned for 14 days, and each step has a rollback.

### Do you need my DNS password?

No. You or your IT provider apply the records I give you, or you give me a limited DNS role you can revoke.

## Talk about your case

15 minutes, no commitment. Or write to [jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com).

[Book 15 min](https://cal.com/viralclip-studio/15min)[All services](https://jeiperd-servicios.vercel.app/#servicios)

## Frequently asked questions

### How much does DMARC setup to p=reject cost for one small business domain?

It starts at $400 for one domain with up to 5 sending services. Each project is quoted in writing before any work starts.

### What is the difference between the Starter, Growth and Multi-domain DMARC plans?

Starter is $400 for one domain and up to 5 senders. Growth is $800 for up to 12 senders. Multi-domain is $1,200 for several domains or subdomains.

### How long does it take to get a domain from p=none to p=reject?

Between 2 and 6 weeks, staged on purpose. The time depends on how many services send as you and how quickly each DNS change gets approved.

### Why can't you just switch my DMARC policy to reject on day one?

Because the policy only tightens when the data says it is safe: at least 98% of legitimate mail aligned for 14 days at each step. Jumping ahead risks blocking real email.

### How and when do I pay for the DMARC service?

By card through Creem. How the total is split between start and finish is set in the written scope you sign before any work begins.

### What happens after I book and pay for the setup?

You sign the scope document and make the first payment, then give me the domain, mail systems and a technical contact. The first DNS step turns on reports, with your written approval.

### What do I need to give you to get started?

The domain, DNS access or someone who can publish records, the list of tools that send email (CRM, invoicing, newsletters, website forms) and a technical contact.

### How fast does my IT person need to publish the DNS records you send?

As soon as they reasonably can. The timeline assumes DNS changes are approved quickly, and slow approvals push the project toward the long end of the range.

### Will you change my DNS records without asking me first?

No. Every DNS change needs your written approval before it is published, and every step has a rollback plan.

### What exactly do I receive at the end of a DMARC project?

The list of every service that sends as you, SPF and DKIM fixes for each legitimate sender, the exact DNS record for each stage, rollback plans and a final report with a before and after.

### What does monthly DMARC monitoring include and what does it cost?

Reports, alerts about new senders and a monthly report. It is optional and billed monthly at $49, $99 or $150 depending on the plan.

### Do I have to pay for monitoring after the setup is finished?

No, monitoring is optional and separate from the setup fee. It is the way to notice new services that start sending as your domain later.

### What is in the monthly DMARC report?

The current policy, how much legitimate mail is aligned, new senders found, spoofing attempts, any incidents, and what is needed from you, in plain language.

### Is the DMARC setup a one-time fee or a subscription?

The setup is a one-time payment. Monitoring is the only recurring item, and it is optional.

### Can I see how your DMARC tool works before hiring you?

Yes. There is a live demo with fictional data (the domain ortega-lane.test and documentation IP ranges), and the page links the source code. No client data was used.

### Is the code of your DMARC report reader open source?

The page links the source code, and the repository states an MIT license. The demo runs on invented data, not on any client's reports.

### What if more than 5 services send email as my domain?

The Growth plan covers up to 12 senders at $800. For more than that, the project is quoted in writing before any work.

### I have several domains and subdomains. How is that priced?

The Multi-domain plan is $1,200 and covers several domains or subdomains. Because each project is quoted in writing, the final figure is confirmed before work starts.

### What if one of my email platforms cannot sign DKIM?

Fixing third-party platforms that cannot sign DKIM is not included. The report will show which sender it is, so you can switch it, send from a subdomain or ask the vendor.

### Do you promise that my emails will always reach the inbox?

No. Inbox placement depends on each receiving provider, and that is not promised. DMARC helps prove who sent a message; it does not decide where it lands.

### How do you find every service that sends email as my domain?

By reading 1 to 2 weeks of DMARC aggregate reports and comparing them with your list. Doubtful sources are confirmed with you, never guessed.

### What are DMARC aggregate reports and who sends them?

They are XML summaries that mailbox providers send to the address in your rua tag. They show which IPs sent mail using your domain and whether SPF and DKIM passed.

### What is the difference between p=none, p=quarantine and p=reject?

With none, receivers only report. With quarantine, failing mail is usually sent to spam. With reject, failing mail is refused. Each receiver decides how strictly to apply it.

### What does pct=25 mean in a DMARC record?

It applies your policy to 25% of the messages that fail DMARC. It lets you tighten gradually, for example quarantine at 25%, then 100%, before moving to reject.

### What is the difference between SPF alignment and DKIM alignment?

DMARC passes when SPF or DKIM passes and its domain matches the visible From domain. A sender can pass SPF yet still fail DMARC if the domains do not match.

### Why does SPF have a limit of 10 DNS lookups?

The SPF standard caps the lookups from includes and similar terms at 10. Going over makes the record invalid for some receivers, so fixing SPF often means trimming unused services.

### Can my domain have two SPF records?

No. A domain should publish a single SPF TXT record. Two records can make SPF fail, so they need to be merged into one.

### What is a DKIM selector and where is it published?

A selector is a label that points to a public key in a TXT record under _domainkey on your domain. Each sending service usually has its own selector.

### Does email forwarding break DMARC?

It can. Forwarding often breaks SPF, while DKIM usually survives if the message is not changed. Mailing lists that edit messages can break DKIM too.

### Does DMARC protect me from lookalike domains?

No. DMARC protects your exact domain from being used as the sender. Domains that only look similar need other measures, such as monitoring and takedown requests.

### Do I need DMARC if I only send a few emails per month?

The Google and Yahoo requirements target bulk senders, but any domain left at p=none can still be spoofed for fake invoices. A staged policy can still make sense for small senders.

### What do Google and Yahoo require from bulk senders?

Since 2024 they ask bulk senders for SPF, DKIM and DMARC. Exact thresholds and details are set by each provider, so check their current sender guidelines.

### Is leaving DMARC at p=none enough?

It is a start, because it gives you reports, but it does not block anything. A domain at p=none can still be spoofed.

### Will p=reject stop all phishing aimed at my customers?

No. It only blocks messages that spoof your exact domain and fail DMARC. Lookalike domains and compromised real accounts need other defenses.

### What does the rollback plan look like at each stage?

Each stage has its own way back: lowering pct or returning to the previous policy by editing the DMARC TXT record. You see it before you approve the step.

### How long does a DMARC DNS change take to apply?

It depends on the TTL of the record and on each receiver's caching, from minutes to hours. Lowering the TTL before a change helps a rollback take effect faster.

### Where do the DMARC reports go and who can read them?

To a mailbox set in your rua tag. The reports and sender lists are treated as confidential, stored outside public repositories and deleted 30 days after the engagement ends.

### Do you scan my servers or systems during the project?

No. Active scanning is not part of the service. The work uses public DNS records and the reports your own domain receives.

### Which email platforms do you fix SPF and DKIM for?

Each legitimate sender found in your reports, such as Google, Microsoft, Mailchimp or an invoicing tool, as long as the platform can sign DKIM.

### Can I set up DMARC myself with a free tool instead of hiring you?

You can. The hard parts are finding every sender and tightening safely, which is what the staged plan and rollbacks cover. The trade-off is your time against the fee.

### How is this different from just buying a DMARC monitoring tool?

A tool shows reports. This service also reads them, fixes SPF and DKIM for each sender, tightens the policy in stages and sends a monthly report.

### What if a tool I forgot about is sending email as my domain?

That is what the first weeks of reports are for. It gets listed and fixed or classified as spoofing before the policy gets stricter.

### What if a new legitimate sender appears after p=reject?

Its mail may be refused until it is aligned. Monitoring flags new senders so they can be fixed, and the rollback lets you ease the policy if something important is affected.

### Who is responsible if something goes wrong during the project?

That is set in the written scope document you sign before work starts. Have your lawyer review it if your company requires it.

### Can I talk to you before paying anything?

Yes. There is a free 15-minute call with no commitment, or you can write to jeremy@jeiperdservices.com or use WhatsApp.

### Do you offer the service in Spanish as well as English?

Yes. The service page and the scope document exist in English and Spanish.

### Where is the provider located?

Jeiperd Solutions is based in the Dominican Republic and works remotely with clients in English and Spanish.

### What happens if my team is slow to approve the DNS changes?

The timeline stretches within the 2 to 6 week range. The second payment falls due at p=reject or at week 6, whichever comes first.

### Should a domain I never send email from get a DMARC policy too?

Many people publish p=reject for parked domains, with an empty SPF record, to prevent spoofing. It is a technical option to discuss for your case.

### Do subdomains need their own DMARC policy?

A subdomain inherits the main domain's policy unless the record sets a different one with the sp tag or the subdomain publishes its own. Subdomains that send mail should be checked.
