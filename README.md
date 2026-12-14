# ai-agent-project-ideas — 100 AI agent project ideas with build steps and evaluation checks

100 AI agent project ideas, each with build steps, a "done when" checklist, data-flow notes and checked references.

Every idea is a short build spec: the problem, who it is for, the inputs and tools, 5 to 8 build steps, a **Done when** checklist you can use as acceptance tests, and **Risks**. Each idea says whether it works with a local model (`local_llm`), what it costs (`free`, `low`, `paid`) and whether data leaves your machine (`data_leaves_machine`).

- Pick by level: beginner, intermediate or advanced.
- Pick local-only ideas with [Which projects run with a local LLM?](docs/local-llm-projects.md)
- Check [which ideas are risky with personal data](docs/personal-data-risks.md) before you start.
- Machine-readable list: [`ideas.json`](ideas.json).

**100 ideas** in 10 categories.

## Learning paths

### Path 1: Your first agent (beginner)

Small, local, low-risk projects that teach prompting, structured output and checking a model's work.

1. [CSV explainer](ideas/data-and-analytics/csv-explainer.md)
2. [Commit message writer](ideas/software-development/commit-message-writer.md)
3. [Paper summarizer](ideas/research-and-knowledge/paper-summarizer.md)
4. [Personal notes search](ideas/research-and-knowledge/personal-notes-search.md)
5. [Flashcard generator](ideas/education-and-learning/flashcard-generator.md)
6. [Changelog writer](ideas/writing-and-content/changelog-writer.md)
7. [FAQ answer bot](ideas/customer-support/faq-answer-bot.md)
8. [CI failure explainer](ideas/devops-and-automation/ci-failure-explainer.md)

### Path 2: Tools, retrieval and checks (intermediate)

Projects that add retrieval, code-side verification and review steps.

1. [Codebase Q&A assistant](ideas/software-development/codebase-qa-assistant.md)
2. [SQL question answerer](ideas/data-and-analytics/sql-question-answerer.md)
3. [Data quality reporter](ideas/data-and-analytics/data-quality-reporter.md)
4. [Invoice data extractor](ideas/business-and-finance/invoice-data-extractor.md)
5. [PII redactor](ideas/security-and-privacy/pii-redactor.md)
6. [Runbook assistant](ideas/devops-and-automation/runbook-assistant.md)
7. [Reply draft assistant](ideas/customer-support/reply-draft-assistant.md)
8. [Dashboard anomaly narrator](ideas/data-and-analytics/dashboard-anomaly-narrator.md)

### Path 3: Careful autonomy (advanced)

Agents that act, test their own work or touch sensitive systems, with limits and approvals.

1. [Code migration assistant](ideas/software-development/code-migration-assistant.md)
2. [Issue to pull request agent](ideas/software-development/issue-to-pull-request-agent.md)
3. [Flaky test investigator](ideas/software-development/flaky-test-investigator.md)
4. [Prompt injection tester](ideas/security-and-privacy/prompt-injection-tester.md)
5. [Alert noise reducer](ideas/devops-and-automation/alert-noise-reducer.md)
6. [Browser task automation agent](ideas/devops-and-automation/browser-task-automation-agent.md)
7. [Contract clause flagger](ideas/business-and-finance/contract-clause-flagger.md)
8. [Threat model assistant](ideas/security-and-privacy/threat-model-assistant.md)

## All ideas by category

### Software Development (10)

Agents that read, review, test and change code.

| Idea | Level | Local LLM | Cost | Data leaves machine |
|---|---|---|---|---|
| [API docs from code](ideas/software-development/api-docs-from-code.md) | beginner | yes | free | no |
| [Commit message writer](ideas/software-development/commit-message-writer.md) | beginner | yes | free | no |
| [PR risk summarizer](ideas/software-development/pr-risk-summarizer.md) | beginner | yes | free | no |
| [Bug report triager](ideas/software-development/bug-report-triager.md) | intermediate | yes | free | no |
| [Codebase Q&A assistant](ideas/software-development/codebase-qa-assistant.md) | intermediate | yes | free | no |
| [Dependency update reviewer](ideas/software-development/dependency-update-reviewer.md) | intermediate | yes | free | no |
| [Test gap finder](ideas/software-development/test-gap-finder.md) | intermediate | yes | free | no |
| [Code migration assistant](ideas/software-development/code-migration-assistant.md) | advanced | yes | low | no |
| [Flaky test investigator](ideas/software-development/flaky-test-investigator.md) | advanced | no | paid | yes |
| [Issue to pull request agent](ideas/software-development/issue-to-pull-request-agent.md) | advanced | no | paid | yes |

### Data And Analytics (10)

Agents that profile, clean, query and explain data.

| Idea | Level | Local LLM | Cost | Data leaves machine |
|---|---|---|---|---|
| [CSV explainer](ideas/data-and-analytics/csv-explainer.md) | beginner | yes | free | no |
| [Log pattern summarizer](ideas/data-and-analytics/log-pattern-summarizer.md) | beginner | yes | free | no |
| [Spreadsheet cleaner](ideas/data-and-analytics/spreadsheet-cleaner.md) | beginner | yes | free | no |
| [Dashboard anomaly narrator](ideas/data-and-analytics/dashboard-anomaly-narrator.md) | intermediate | yes | free | no |
| [Data catalog describer](ideas/data-and-analytics/data-catalog-describer.md) | intermediate | yes | free | no |
| [Data quality reporter](ideas/data-and-analytics/data-quality-reporter.md) | intermediate | yes | free | no |
| [Notebook reviewer](ideas/data-and-analytics/notebook-reviewer.md) | intermediate | yes | free | no |
| [SQL question answerer](ideas/data-and-analytics/sql-question-answerer.md) | intermediate | yes | free | no |
| [Survey response themer](ideas/data-and-analytics/survey-response-themer.md) | intermediate | yes | free | no |
| [Forecasting sanity checker](ideas/data-and-analytics/forecasting-sanity-checker.md) | advanced | yes | free | no |

### Research And Knowledge (10)

Agents that read sources, check claims and organise what you know.

| Idea | Level | Local LLM | Cost | Data leaves machine |
|---|---|---|---|---|
| [Paper summarizer](ideas/research-and-knowledge/paper-summarizer.md) | beginner | yes | free | no |
| [Personal notes search](ideas/research-and-knowledge/personal-notes-search.md) | beginner | yes | free | no |
| [Reading list prioritizer](ideas/research-and-knowledge/reading-list-prioritizer.md) | beginner | yes | free | no |
| [Citation checker](ideas/research-and-knowledge/citation-checker.md) | intermediate | yes | free | yes |
| [Interview transcript coder](ideas/research-and-knowledge/interview-transcript-coder.md) | intermediate | yes | free | no |
| [Meeting notes to knowledge base](ideas/research-and-knowledge/meeting-notes-to-knowledge-base.md) | intermediate | yes | free | no |
| [Web research brief agent](ideas/research-and-knowledge/web-research-brief-agent.md) | intermediate | no | low | yes |
| [Claim fact checker](ideas/research-and-knowledge/claim-fact-checker.md) | advanced | no | paid | yes |
| [Literature gap finder](ideas/research-and-knowledge/literature-gap-finder.md) | advanced | yes | low | no |
| [Patent prior art scout](ideas/research-and-knowledge/patent-prior-art-scout.md) | advanced | no | low | yes |

### Customer Support (10)

Agents that route tickets, draft replies and find documentation gaps.

| Idea | Level | Local LLM | Cost | Data leaves machine |
|---|---|---|---|---|
| [FAQ answer bot](ideas/customer-support/faq-answer-bot.md) | beginner | yes | free | no |
| [Onboarding email assistant](ideas/customer-support/onboarding-email-assistant.md) | beginner | yes | free | no |
| [Support ticket router](ideas/customer-support/support-ticket-router.md) | beginner | yes | free | no |
| [Knowledge base gap finder](ideas/customer-support/knowledge-base-gap-finder.md) | intermediate | yes | free | no |
| [Multilingual support translator](ideas/customer-support/multilingual-support-translator.md) | intermediate | no | low | yes |
| [Refund policy checker](ideas/customer-support/refund-policy-checker.md) | intermediate | yes | free | no |
| [Reply draft assistant](ideas/customer-support/reply-draft-assistant.md) | intermediate | yes | free | no |
| [Sentiment escalation watcher](ideas/customer-support/sentiment-escalation-watcher.md) | intermediate | yes | free | no |
| [Call transcript QA scorer](ideas/customer-support/call-transcript-qa-scorer.md) | advanced | yes | low | no |
| [Churn signal detector](ideas/customer-support/churn-signal-detector.md) | advanced | yes | free | no |

### Writing And Content (10)

Agents that outline, edit, check and repurpose text.

| Idea | Level | Local LLM | Cost | Data leaves machine |
|---|---|---|---|---|
| [Alt text writer](ideas/writing-and-content/alt-text-writer.md) | beginner | yes | free | no |
| [Blog outline generator](ideas/writing-and-content/blog-outline-generator.md) | beginner | yes | free | no |
| [Changelog writer](ideas/writing-and-content/changelog-writer.md) | beginner | yes | free | no |
| [Social post repurposer](ideas/writing-and-content/social-post-repurposer.md) | beginner | yes | free | no |
| [Newsletter digest builder](ideas/writing-and-content/newsletter-digest-builder.md) | intermediate | yes | free | yes |
| [SEO brief builder](ideas/writing-and-content/seo-brief-builder.md) | intermediate | no | low | yes |
| [Style guide checker](ideas/writing-and-content/style-guide-checker.md) | intermediate | yes | free | no |
| [Translation glossary keeper](ideas/writing-and-content/translation-glossary-keeper.md) | intermediate | yes | free | no |
| [Long document editor agent](ideas/writing-and-content/long-document-editor-agent.md) | advanced | yes | low | no |
| [Press release fact checker](ideas/writing-and-content/press-release-fact-checker.md) | advanced | yes | free | no |

### Personal Productivity (10)

Agents for your own inbox, calendar, notes and tasks.

| Idea | Level | Local LLM | Cost | Data leaves machine |
|---|---|---|---|---|
| [Daily planner agent](ideas/personal-productivity/daily-planner-agent.md) | beginner | yes | free | no |
| [Habit check-in coach](ideas/personal-productivity/habit-check-in-coach.md) | beginner | yes | free | no |
| [Reading highlights reviewer](ideas/personal-productivity/reading-highlights-reviewer.md) | beginner | yes | free | no |
| [Task extractor from chats](ideas/personal-productivity/task-extractor-from-chats.md) | beginner | yes | free | no |
| [Email triage assistant](ideas/personal-productivity/email-triage-assistant.md) | intermediate | yes | free | no |
| [Meeting prep briefer](ideas/personal-productivity/meeting-prep-briefer.md) | intermediate | yes | free | no |
| [Receipt organizer](ideas/personal-productivity/receipt-organizer.md) | intermediate | yes | free | no |
| [Travel itinerary planner](ideas/personal-productivity/travel-itinerary-planner.md) | intermediate | no | low | yes |
| [Voice memo organizer](ideas/personal-productivity/voice-memo-organizer.md) | intermediate | yes | free | no |
| [Calendar conflict resolver](ideas/personal-productivity/calendar-conflict-resolver.md) | advanced | yes | free | no |

### Education And Learning (10)

Agents that help people study, practise and get feedback.

| Idea | Level | Local LLM | Cost | Data leaves machine |
|---|---|---|---|---|
| [Flashcard generator](ideas/education-and-learning/flashcard-generator.md) | beginner | yes | free | no |
| [Learning path planner](ideas/education-and-learning/learning-path-planner.md) | beginner | yes | free | no |
| [Lecture note condenser](ideas/education-and-learning/lecture-note-condenser.md) | beginner | yes | free | no |
| [Quiz builder from notes](ideas/education-and-learning/quiz-builder-from-notes.md) | beginner | yes | free | no |
| [Code tutor agent](ideas/education-and-learning/code-tutor-agent.md) | intermediate | yes | free | no |
| [Course material assistant](ideas/education-and-learning/course-material-assistant.md) | intermediate | yes | free | no |
| [Essay feedback agent](ideas/education-and-learning/essay-feedback-agent.md) | intermediate | yes | free | no |
| [Exam practice grader](ideas/education-and-learning/exam-practice-grader.md) | intermediate | yes | free | no |
| [Language conversation partner](ideas/education-and-learning/language-conversation-partner.md) | intermediate | yes | free | no |
| [Misconception detector](ideas/education-and-learning/misconception-detector.md) | advanced | yes | low | no |

### Business And Finance (10)

Agents for documents, numbers and research in a company.

| Idea | Level | Local LLM | Cost | Data leaves machine |
|---|---|---|---|---|
| [Expense category assistant](ideas/business-and-finance/expense-category-assistant.md) | beginner | yes | free | no |
| [Meeting action tracker](ideas/business-and-finance/meeting-action-tracker.md) | beginner | yes | free | no |
| [Budget variance explainer](ideas/business-and-finance/budget-variance-explainer.md) | intermediate | yes | free | no |
| [Competitor update watcher](ideas/business-and-finance/competitor-update-watcher.md) | intermediate | yes | free | yes |
| [Invoice data extractor](ideas/business-and-finance/invoice-data-extractor.md) | intermediate | yes | free | no |
| [Lead research assistant](ideas/business-and-finance/lead-research-assistant.md) | intermediate | no | low | yes |
| [Sales call summarizer](ideas/business-and-finance/sales-call-summarizer.md) | intermediate | yes | free | no |
| [Contract clause flagger](ideas/business-and-finance/contract-clause-flagger.md) | advanced | yes | low | no |
| [Market sizing checker](ideas/business-and-finance/market-sizing-checker.md) | advanced | yes | free | no |
| [RFP answer drafter](ideas/business-and-finance/rfp-answer-drafter.md) | advanced | yes | low | no |

### Security And Privacy (10)

Agents that find leaks, explain risks and protect personal data.

| Idea | Level | Local LLM | Cost | Data leaves machine |
|---|---|---|---|---|
| [Phishing email explainer](ideas/security-and-privacy/phishing-email-explainer.md) | beginner | yes | free | no |
| [Secret leak scanner explainer](ideas/security-and-privacy/secret-leak-scanner-explainer.md) | beginner | yes | free | no |
| [Dependency vulnerability triager](ideas/security-and-privacy/dependency-vulnerability-triager.md) | intermediate | yes | free | yes |
| [Incident timeline builder](ideas/security-and-privacy/incident-timeline-builder.md) | intermediate | yes | free | no |
| [PII redactor](ideas/security-and-privacy/pii-redactor.md) | intermediate | yes | free | no |
| [Privacy policy diff reader](ideas/security-and-privacy/privacy-policy-diff-reader.md) | intermediate | yes | free | yes |
| [Security questionnaire answerer](ideas/security-and-privacy/security-question-answerer.md) | intermediate | yes | low | no |
| [Access review assistant](ideas/security-and-privacy/access-review-assistant.md) | advanced | yes | free | no |
| [Prompt injection tester](ideas/security-and-privacy/prompt-injection-tester.md) | advanced | yes | free | no |
| [Threat model assistant](ideas/security-and-privacy/threat-model-assistant.md) | advanced | yes | low | no |

### Devops And Automation (10)

Agents that explain failures, tame alerts and automate operations.

| Idea | Level | Local LLM | Cost | Data leaves machine |
|---|---|---|---|---|
| [CI failure explainer](ideas/devops-and-automation/ci-failure-explainer.md) | beginner | yes | free | no |
| [Cron job doctor](ideas/devops-and-automation/cron-job-doctor.md) | beginner | yes | free | no |
| [On-call handoff writer](ideas/devops-and-automation/on-call-handoff-writer.md) | beginner | yes | free | no |
| [Release notes compiler](ideas/devops-and-automation/release-notes-compiler.md) | beginner | yes | free | no |
| [Cost anomaly explainer](ideas/devops-and-automation/cost-anomaly-explainer.md) | intermediate | yes | free | no |
| [Docker image slimmer](ideas/devops-and-automation/docker-image-slimmer.md) | intermediate | yes | free | no |
| [Runbook assistant](ideas/devops-and-automation/runbook-assistant.md) | intermediate | yes | free | no |
| [Alert noise reducer](ideas/devops-and-automation/alert-noise-reducer.md) | advanced | yes | free | no |
| [Browser task automation agent](ideas/devops-and-automation/browser-task-automation-agent.md) | advanced | no | paid | yes |
| [Infrastructure drift explainer](ideas/devops-and-automation/infrastructure-drift-explainer.md) | advanced | yes | low | no |

## For coding agents

```
To suggest a project, read ideas.json (fields: slug, title, difficulty, local_llm, cost, data_leaves_machine, tags).
Filter by the user's level and whether they want local-only; open ideas/<category>/<slug>.md for steps.
Treat "done when" items as the acceptance tests for the build.
```

## How the list is kept honest

- `scripts/validate.py` checks every idea file: required fields, allowed values, section order, 5 to 8 steps, at least 3 done-when items, and a Risks text for sensitive ideas.
- `scripts/check_links.py` runs weekly and checks every referenced repository (exists, not archived, licensed, pushed in the last two years). Problems go into one tracking issue. A rate limit never marks an entry as broken.
- This README, `ideas.json` and two docs pages are generated by `scripts/render.py`, so they cannot drift from the idea files.

## Compared with 500-AI-Agents-Projects

[ashishpatel26/500-AI-Agents-Projects](https://github.com/ashishpatel26/500-AI-Agents-Projects) links a far larger number of existing agent repositories by industry and framework. This list has fewer entries and gives each one a build spec. See [docs/vs-500-ai-agents-projects.md](docs/vs-500-ai-agents-projects.md).

## Add an idea

Open an issue with the **Idea** form, or add `ideas/<category>/<slug>.md` and run:

```bash
uv sync
uv run python scripts/validate.py
uv run python scripts/render.py
```

## What this is not

No runnable implementations of the ideas, no website or idea generator, no framework rankings or benchmarks, no sponsored or affiliate entries.

## License

Ideas and docs: CC BY 4.0 (see `LICENSE-CONTENT.md`). Scripts: MIT (see `LICENSE`).
