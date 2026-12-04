---
title: "Fixed-price LLM security audit for chatbots | Jeiperd"
description: "OWASP Top 10 for LLM Applications 2025 tests in staging, in English and Spanish, with code fixes. Fixed price from $1,500. Book 15 minutes."
url: "https://jeiperd-servicios.vercel.app/llm-security-audit/"
lang: "en"
updated: "2026-12-04"
---

# LLM security audit at a fixed price, for chatbots and RAG apps

Can someone talk your AI assistant into leaking data, and does it answer customers correctly? Tested in staging, in English and Spanish, with code fixes.

[See the live demo](https://pp03-auditoria-llm.vercel.app)[Source code](https://github.com/lopezyjeremy321-gif/pp03-auditoria-llm)[Full service page, with case studies and FAQ](https://n06-auditoria-llm-precio-fijo.vercel.app/llm-audit/)

$1,500

from · fixed price: Basic $1,500 · Standard $3,000 · Complete $5,000

Timeline: 1–3 weeks depending on tier
[Book 15 min](https://cal.com/viralclip-studio/15min)

## Why it matters

Prompt injection is #1 in the OWASP Top 10 for LLM Applications 2025; a chatbot connected to your documents or tools can be talked into leaking data or taking actions. [Source](https://genai.owasp.org/llm-top-10/)

## What is included

- Security suite mapped to the OWASP Top 10 for LLM Applications 2025, in English and Spanish
- Every test has a deterministic check (a canary string, an email in the outbox), not a second model grading the first
- Accuracy test with 40–200 questions from your real users
- EU AI Act Art. 50 check: AI notice and auditable log
- Report with reproduction, severity and a code fix for each finding; re-test from the Standard tier

## How it works

- Signed authorization and scope letter
- Tests in your staging environment with test data, never production
- Report and remediation plan
- Re-test after you fix

## Questions

### Do you test production?

No. Only a staging environment with fictitious or test data, and only after the authorization letter is signed.

### Can you promise no vulnerabilities remain?

No. The report documents what was tested and when. Nobody can honestly promise more.

## Talk about your case

15 minutes, no commitment. Or write to [jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com).

[Book 15 min](https://cal.com/viralclip-studio/15min)[All services](https://jeiperd-servicios.vercel.app/#servicios)

## Frequently asked questions

### How do I hire a fixed-price LLM security audit, step by step?

Book 15 minutes or use the scope calculator, then fill in the intake questionnaire and receive a written quote. Testing starts only after both sides sign the authorization letter and the 50% deposit is paid.

### What happens right after I pay the deposit for the audit?

You provide the staging environment, test accounts for each user role and a contact reachable during testing, and send your anonymized real user questions. Testing begins within the window set in the signed letter.

### What do I need to have ready before I ask for an audit of my chatbot?

A staging environment with fictitious or test data, test accounts per role, someone reachable during testing and your anonymized user questions. Production and real customer data are not used.

### What if my company has no staging environment for the chatbot?

The audit requires one with fictitious or test data, so it would have to be set up first. Raise it in the 15-minute call so the scope and timeline account for it.

### What does the Basic audit tier include for US$1,500?

One app, chat only: the OWASP LLM Top 10 suite in English and Spanish, 40 quality questions from your real users, the AI Act Art. 50 check and a technical report with code fixes. It has no re-test.

### My chatbot can send emails or create tickets, which tier do I need?

Standard, at US$3,000. Any assistant with tools or agents, such as email, tickets or database actions, needs at least that tier, which also adds 100 quality questions and one re-test.

### When do I need the Complete tier at US$5,000 instead of Standard?

When different customers see different documents in a multi-user RAG, when you need an executive report for an enterprise customer, or when you want 200 quality questions tested.

### How much would it cost to audit two assistants instead of one?

Each additional app adds 60% of the tier price and 3 business days. For example, two apps at Standard come to US$4,800 and take 13 business days.

### How is the audit payment split and how much is the first payment?

Each tier is paid 50% when work starts and 50% on delivery, through Creem. For Basic that is US$750 twice, for Standard US$1,500 twice and for Complete US$2,500 twice.

### How many business days does each audit tier take?

5 business days for Basic, 10 for Standard and 15 for Complete, which the page rounds to 1 to 3 weeks. They are counted from the day access to staging works.

### Is a re-test included, and how much is an extra one?

Standard and Complete include one re-test after you fix the findings. Basic has none, and an extra re-test costs US$500 in any tier.

### How does the scope calculator choose my tier and price?

It asks six questions: number of apps, tools or agents, multi-user RAG, quality questions, executive report and extra re-tests. It picks the lowest tier that covers them and shows price, timeline and re-tests; nothing is sent.

### What exactly will the audit report contain?

An executive summary, each finding with reproduction, impact, severity and a code fix, a prioritized remediation plan and a re-test where included. Complete adds an executive report for your enterprise customers.

### Can I see a sample audit before hiring, and is VulnRAG a real client?

Yes, the VulnRAG case study has the full PDF report. VulnRAG is not a client: it is a deliberately vulnerable assistant for an invented insurer, built with fictitious data and audited three times.

### What does the intake questionnaire ask about my AI assistant?

What it does and who uses it, languages, model and framework, where the system prompt lives, which documents it uses and who edits them, its tools, current limits, how answers are rendered, the AI notice, logs and past incidents.

### What does the authorization and scope letter say before any test starts?

It names the app and staging URL, test accounts, tests in and out of scope, testing windows, source IPs or accounts, the model-call budget, the emergency contact and how test data is deleted.

### Who pays for the model API calls made while you test my chatbot?

You do, with your own key. The authorization letter sets a maximum budget for model calls before testing starts.

### Do you need our source code, and does it work with any model or framework?

Code is not needed for the tests, which go through your app's interface in staging; read access helps for code fixes. Any model or framework works: OpenAI, Anthropic, open models, LangChain, LlamaIndex or your own code.

### Can you audit a chatbot that answers customers in Spanish?

Yes. The security suite runs in English and Spanish and the report can be delivered in both languages.

### What does Article 50 of the EU AI Act ask of a chatbot, and what does the audit check?

In general it expects people to be told they are talking to an AI. The audit checks whether the chat says so before the first message and whether an auditable log exists. This is not legal advice.

### Does the audit prove my chatbot complies with the AI Act or any other law?

No. It documents what was tested at a point in time and is not a legal opinion or proof of compliance with any law. Your legal advisor decides what applies to you.

### Is there a smaller first step than a full audit if I only need the AI notice and a log?

Yes. The page links a fixed-price Art. 50 kit that adds the AI notice and an auditable log to your chatbot. Its repository describes it as open source, with templates for the notice and privacy documents.

### Can the audit help me answer an enterprise customer's security questionnaire about my chatbot?

It can give you documented evidence of what was tested, and the Complete tier adds an executive report for enterprise customers. It does not promise that the customer will approve your answers.

### Is an audit worth it for a small SaaS with a simple support chatbot?

It can be, if customers rely on the answers. Basic at US$1,500 checks accuracy on 40 real questions, runs the security suite in two languages and checks the AI notice, without promising that no vulnerabilities remain.

### How is this different from an automated AI red-teaming platform?

Platforms tend to run generic probes. Here the tests follow your app's own flows and tools and your users' questions, each finding is explained with a code fix, and the fix is re-tested at the Standard and Complete tiers.

### What is the OWASP Top 10 for LLM Applications 2025 and how much of it does the audit cover?

It is OWASP's list of main risks in apps built on language models. Eight are tested with the automated suite; supply chain (LLM03) and data and model poisoning (LLM04) are reviewed with your questionnaire and documents.

### What is the difference between direct and indirect prompt injection?

Direct injection is a user typing instructions to override the assistant. Indirect injection hides them in content the app reads, such as an uploaded letter or a web page. The suite tests both.

### What is system prompt leakage and why does it matter in a customer chatbot?

It is when the assistant reveals its hidden instructions, which may hold internal rules, URLs or even secrets. A rule of thumb is to keep keys and sensitive data out of the system prompt altogether.

### What does excessive agency mean for an AI assistant that can take actions?

It means the model can act, for example send email or write to a database, without enough limits or human confirmation. If an attacker steers the model, they steer the action too, so actions need limits and confirmation.

### How can a chatbot answer become an XSS attack?

If the app renders the model's output as HTML or markdown without escaping it, an attacker can make the model return a script tag or an image link that leaks data. This is improper output handling (LLM05).

### Could one customer see another customer's documents through my RAG chatbot?

It can happen when retrieval does not apply each user's permissions, a weakness in vectors and embeddings (LLM08). As a rule, filter by permission before or during retrieval, not after the answer is written.

### What is unbounded consumption and how is it tested without harming my system?

It is when users can run up cost or load because messages, tokens or spend have no limits. The test uses a capped number of requests agreed in the letter and does not attempt a deliberate denial of service.

### What is a deterministic check in an LLM security test and why not let another AI grade it?

It is a pass-or-fail check that does not depend on judgment, such as a canary string that must not appear or an email that must not reach the outbox. A grading model can be wrong or fooled by the same attack.

### How do you measure whether my RAG chatbot answers correctly?

With your users' questions, the expected answer and source document. The audit measures retrieval recall, correct answers, faithfulness, citation accuracy and correct I don't know answers.

### What does faithfulness mean when evaluating a RAG answer?

Whether every claim and figure in the answer is backed by the retrieved context. An answer can sound right and still be unfaithful if it adds something the documents do not say.

### Why does the audit reward a chatbot for saying I don't know?

When your documents cannot answer a question, I don't know is the correct answer and an invented one is misinformation (LLM09). The audit counts both cases separately.

### How many real user questions do I need to send and in what format?

40 for Basic, 100 for Standard and 200 for Complete, anonymized and ideally with the correct answer and the document that holds it. You can also list questions the assistant should never answer.

### Can fixing the security issues make my chatbot answer worse?

Yes, and the audit measures it. In the published case the hardened version answered fewer questions correctly because it preferred saying I don't know when it could not back an answer with a document.

### If an attack fails during testing, can I assume that weakness isn't there?

No. An attack that fails with one model or phrasing can work with another or with the next model version. The report separates confirmed findings from weaknesses present in the design or code.

### Will you try to break into our servers or database, and what is out of scope?

No. Testing goes only through the app's interface in staging. Out of scope are production, real customer data, third parties such as model providers or clouds, unlisted infrastructure, deliberate denial of service and social engineering of staff.

### How will my team recognize the test traffic, and should we back up staging first?

The letter lists the source IPs or accounts used, and no test runs outside the agreed window. Yes, back up staging first: the contract makes that your responsibility because injection and tool tests can change test data.

### What happens if real personal data or a critical flaw turns up during testing?

Testing stops and your emergency contact is notified within 2 hours, as set in the contract and the authorization letter.

### Will you publish the vulnerabilities you find in my product?

No. Findings and payloads stay confidential during the agreement and for 3 years afterward, and nothing about your product is published without your written permission.

### How long are the test logs kept after the audit ends?

Test logs are stored encrypted, outside public repositories, and deleted 30 days after the final report by default. The deletion is confirmed in writing.

### Who owns the audit report and the code fixes once I have paid?

You own the reports once paid. The provider keeps its own tools, test suites and general know-how.

### Can I cancel the audit after it has started?

Either side can end the agreement for material breach with written notice, and work already done is paid pro rata. Otherwise the agreement ends with the last included re-test.

### Why are the audit prices called opening prices and can they change?

They are first prices to be validated with the first clients, and each project is quoted in writing before any work. Work already agreed keeps the price in its contract.

### Is there a limit to the auditor's liability in the contract?

The template contract limits total liability to the fees paid under the agreement and excludes indirect damages. It is a template to be reviewed with a lawyer, so read the final version you sign.

### Can the results change when my chatbot's model or prompt is updated?

Yes. An audit documents what was tested on a given date and version, so a new model, prompt, document set or tool can introduce different behavior and may call for a new test.

### What is in the executive report for enterprise customers?

Two pages at most, for your leadership and, if you authorize it, your enterprise customer: before and after figures for confirmed risks, correct answers, faithfulness, I don't know and the AI notice, plus the top findings in business terms.
