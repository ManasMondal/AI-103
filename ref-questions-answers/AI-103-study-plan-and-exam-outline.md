# AI-103 Exam Outline and Daily Study Plan

**Target exam date:** December 24, 2026  
**Plan period:** November 16–December 24, 2026  
**Plan assumption:** Aim for 60–90 minutes of focused study each day. Adjust the time to fit your schedule, but keep the final two days for revision rather than new topics.

## Exam requirements at a glance

AI-103 is the exam for **Microsoft Certified: Azure AI Apps and Agents Developer Associate**. Microsoft describes the intended candidate as an Azure AI engineer who builds, manages, and deploys AI solutions and agents using Microsoft Foundry. The expected background includes Python application development and familiarity with general AI, generative AI, and Azure services.

The current official study guide says its skills are measured as of **April 16, 2026**:

| Exam domain | Approximate exam weight |
|---|---:|
| Plan and manage an Azure AI solution | 25–30% |
| Implement generative AI and agentic solutions | 30–35% |
| Implement computer vision solutions | 10–15% |
| Implement text analysis solutions | 10–15% |
| Implement information extraction solutions | 10–15% |

The two largest domains account for over half of the stated exam weighting, so give them the most practice time. The exam also expects you to reason about appropriate services and designs—not only memorize product names.

Microsoft reports technical exam scores on a scaled 1–1,000 scale; **700 or higher is passing**. A score of 700 does not necessarily mean 70% of questions correct. Review the current exam page and appointment details for exam language, duration, delivery options, and any changes before test day.

### Official exam and preparation links

- [AI-103 study guide and complete skills measured](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103)
- [Azure AI Apps and Agents Developer Associate certification](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-apps-and-agents-developer-associate)
- [AI-103 practice assessment](https://aka.ms/AI103-PA) — sign in and launch it through AI Skills Navigator.
- [Microsoft exam sandbox](https://aka.ms/examdemo) — practice the exam interface and navigation.
- [Exam scoring and score reports](https://learn.microsoft.com/en-us/credentials/certifications/exam-scoring-reports)
- [Azure AI services documentation](https://learn.microsoft.com/en-us/azure/ai-services/)
- [Microsoft Foundry documentation](https://learn.microsoft.com/en-us/azure/ai-foundry/)
- [Azure AI Search documentation](https://learn.microsoft.com/en-us/azure/search/)
- [Azure AI Speech documentation](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/)
- [Azure AI Document Intelligence documentation](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/)
- [Azure AI Vision documentation](https://learn.microsoft.com/en-us/azure/cognitive-services/computer-vision/)
- [Azure AI Video Indexer documentation](https://learn.microsoft.com/en-us/azure/azure-video-indexer/)

## Daily study plan

For each day, finish with a short closed-book recall: write down the key service choice, why it fits the scenario, and one alternative that would not fit as well. Use the linked study guide as the authority for scope; Microsoft may update exam skills.

| Date | Focus and tasks |
|---|---|
| **Nov 16** | Read the AI-103 study guide once. Record the five domains, their weights, and your confidence (1–5) in each. Confirm your December 24 appointment and exam language. |
| **Nov 17** | Review Python skills you will need to read AI examples: calling APIs/SDKs, handling configuration securely, parsing JSON, exceptions, and asynchronous workflows. Note areas to refresh. |
| **Nov 18** | Learn the Microsoft Foundry landscape and map each study-guide domain to the service or capability it covers. Make a glossary of unfamiliar terms. |
| **Nov 19** | Plan/manage: compare model types (LLMs, small language models, multimodal models, and task-specific tools) and match each to a scenario. Use the Q1–50 PDF as a closed-book diagnostic; mark uncertain items without memorizing its key. |
| **Nov 20** | Plan/manage: study Foundry project setup, model and agent deployments, and infrastructure choices. Sketch a secure, minimal deployment for a simple AI app. |
| **Nov 21** | Plan/manage: retrieval and indexing choices. Explain when you need keyword, semantic, vector, or hybrid retrieval and what data is indexed. |
| **Nov 22** | Plan/manage: identity and access, managed identity, keyless credentials, private networking, and role policies. Make a least-privilege checklist. |
| **Nov 23** | Plan/manage: quotas, scaling, rate limits, cost, and service monitoring. Practice choosing a response to a capacity or latency constraint. |
| **Nov 24** | Plan/manage: responsible AI, safety filters, guardrails, risk detection, evaluations, trace logging, provenance, approvals, and agent tool controls. |
| **Nov 25** | Generative AI: deployment and consumption patterns for text, code, small, and multimodal models. Use the Q50–100 PDF as a closed-book practice set; check each concept in Learn rather than trusting its key. |
| **Nov 26** | Generative AI: prompt design and generation parameters. Practice explaining how a requested change affects output behavior and what it cannot guarantee. |
| **Nov 27** | Generative AI: RAG end to end—ingestion, chunking, indexing, retrieval, grounding, generation, and citations. Draw the data flow. |
| **Nov 28** | Generative AI: compare search and retrieval strategies, including vector, semantic, and hybrid search. Review how relevance and grounding quality are evaluated. |
| **Nov 29** | Generative AI: workflows, tool-augmented flows, multistep reasoning, and evaluation for relevance, quality, safety, and fabrication. |
| **Nov 30** | Generative AI: Foundry SDK/connectors and connecting an application to a Foundry project. Review authentication and configuration choices. |
| **Dec 1** | Agents: define agent role, goal, conversation tracking, and tool schema. Use the Q101–150 PDF as a closed-book practice set; flag unfamiliar concepts for Learn review. |
| **Dec 2** | Agents: tool calling and integrating APIs, custom functions, knowledge stores, search, and content understanding. For each tool, state its input, output, and permissions. |
| **Dec 3** | Agents: retrieval, function calling, and conversation memory. Identify what context belongs in each part of an agent solution. |
| **Dec 4** | Agents: single-agent versus orchestrated multi-agent designs. Draw a workflow and identify handoffs and failure points. |
| **Dec 5** | Agents: autonomous and semiautonomous workflows, human approval, oversight modes, constraints, and safeguards. Practice deciding where approval is necessary. |
| **Dec 6** | Agents: monitoring, evaluation, trace analysis, and error analysis. Review how to diagnose incorrect tool use or poor grounding. |
| **Dec 7** | Take the Q151–161 set and the separate “AI-103 Page 2” PDF as mixed-topic practice. Record only the concepts you missed or guessed; do not treat an answer key as authoritative. |
| **Dec 8** | Operationalization: model reflection, self-critique, and evaluation loops. Distinguish useful evaluation signals from guarantees of correctness. |
| **Dec 9** | Operationalization: observability—traces, token analytics, safety signals, and latency breakdowns. Review deployment and CI/CD integration for Foundry projects. |
| **Dec 10** | Take the official AI-103 practice assessment if available. Categorize misses by study-guide domain and update your confidence ratings. |
| **Dec 11** | Computer vision: image and video generation, reference media, editing controls, inpainting, and masks. Review what the platform controls can and cannot do. |
| **Dec 12** | Computer vision: multimodal understanding, captions, visual question answering, alt text, object/region identification, and video segments. |
| **Dec 13** | Computer vision: Content Understanding pipelines and visual-content safety, including embedded text and visual policy requirements. |
| **Dec 14** | Text analysis: entity/topic extraction, summarization, structured JSON, domain adaptation, and compliance-oriented tasks. |
| **Dec 15** | Text analysis: sentiment, tone, sensitive content, safety classification, and translation. Compare Foundry Tools with LLM-powered approaches using scenario constraints. |
| **Dec 16** | Speech: speech-to-text, text-to-speech, custom speech, audio inputs for multimodal reasoning, and speech translation. Review an end-to-end agent audio flow. |
| **Dec 17** | Information extraction: document OCR, layout analysis, field extraction, and multimodal pipelines. Compare document-focused extraction with general RAG ingestion. |
| **Dec 18** | Information extraction: Content Understanding analyzers, structured and Markdown outputs, and clean grounded representations for downstream agents. |
| **Dec 19** | Information extraction: ingestion and enrichment for documents, images, audio, and video; built-in/custom skills; indexing; and connecting retrieval to workflows or agents. |
| **Dec 20** | Build a one-page end-to-end design: ingest documents, extract/enrich, index, retrieve, ground an answer, apply safety, trace the run, and evaluate quality. Use the official practice assessment or mixed questions, then review explanations from Learn. |
| **Dec 21** | Final diagnostic: reattempt only missed/guessed questions from your notes and PDFs, then revisit the exact official objectives behind them. Prepare a short list of remaining weak areas. |
| **Dec 22** | **Revision day 1 — no new topics.** Review plan/manage and generative/agentic domains (the highest-weighted areas), security, RAG, tool use, evaluation, and your error log. Recite service-selection rules from memory. |
| **Dec 23** | **Revision day 2 — no new topics.** Review computer vision, text analysis, speech, and information extraction; skim your one-page notes; use the exam sandbox if needed. Stop early and prepare your test setup and identification. |
| **Dec 24** | **Exam day.** Review only brief notes if helpful. Check the appointment time, identification requirements, travel or online-proctoring setup, and allow time for check-in. Do not try to learn new material today. |

## Using the PDFs responsibly and effectively

The open folder contains these five PDFs:

- `ques 1 to 50 with ans.pdf`
- `ques 50 to 100 with answer.pdf`
- `ques 101 to 150 with answer.pdf`
- `ques 151 to 161 with answer.pdf`
- `AI-103 Page 2.pdf`

Treat these as **unverified practice material**, not as a substitute for Microsoft’s current study guide or official practice assessment. The first two filenames overlap at question 50. For each item you attempt, independently verify the underlying concept in the official documentation and write your own short rationale. Product behavior and exam objectives can change, and an answer key may be incorrect or out of date.

I have not reproduced the dump questions or created a question-by-question answer key/rationale from them. Instead, use this check table in your own notes:

| Set / item | My answer | Confidence | Official Learn source | Why this choice fits the scenario | What I need to review |
|---|---|---:|---|---|---|
| Example: Q1–50 / item ___ |  |  |  |  |  |

## Final readiness checklist

- I can explain each of the five domains and the approximate weighting.
- I can design and justify a secure Foundry app or agent, including model, retrieval, tools, identity, monitoring, and safety choices.
- I can describe a RAG pipeline from ingestion through grounded response and evaluation.
- I can distinguish multimodal, vision, speech, text-analysis, and document-extraction scenarios and select an appropriate capability.
- I completed the official practice assessment where available and reviewed weak areas against the current study guide.
- I know the exam interface from the sandbox and have confirmed appointment logistics.
