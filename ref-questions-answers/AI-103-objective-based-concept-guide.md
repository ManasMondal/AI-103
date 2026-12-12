# AI-103 Objective-Based Concept Guide

This is an original review guide based on Microsoft’s published AI-103 objectives. It is **not** a question-by-question explanation of exam-dump material. Use it to understand the concepts behind service and design choices, then check the current Microsoft Learn study guide before the exam.

**Objective version:** Microsoft lists skills measured as of April 16, 2026.

## 1. Plan and manage an Azure AI solution (25–30%)

### What to know

- Match the model or Foundry capability to the task: language generation, code, multimodal input/output, retrieval, or a task-specific AI capability.
- Plan the Foundry project, deployment, infrastructure, and application integration as one solution.
- Account for quota, throughput, latency, cost, scaling, and operational monitoring.
- Secure access with least privilege, managed identity or other keyless approaches where supported, and appropriate network controls.
- Apply responsible-AI protections and evaluate safety, grounding, quality, and behavior. Keep useful traces and provenance, and add approval controls for consequential actions.

### How to reason about a choice

A suitable design meets the scenario’s functional need while respecting its security, cost, latency, and oversight constraints. Prefer the least complex design that satisfies them. A model or tool that can perform the task is not automatically the best choice if it cannot meet the access, scale, safety, or operational requirements.

**Learn:** [AI-103 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103) · [Microsoft Foundry documentation](https://learn.microsoft.com/en-us/azure/ai-foundry/)

## 2. Implement generative AI and agentic solutions (30–35%)

### What to know

- Deploy and consume appropriate language, code, small, and multimodal models.
- Build retrieval-augmented generation (RAG): prepare and index source material, retrieve relevant evidence, ground a response, and evaluate the result.
- Use prompts, model parameters, workflows, SDKs, and connectors to integrate generation into applications.
- Define an agent’s role, goal, conversation handling, and tools; integrate APIs, search, knowledge, and custom functions.
- Use orchestration only when the scenario needs it; constrain tool access and provide human approval or other safeguards when appropriate.
- Observe and evaluate model and agent behavior with traces, token and latency data, safety signals, and task-relevant quality measures.

### How to reason about a choice

When an answer must be based on changing or private source data, retrieval and grounding are often more appropriate than relying on model memory alone. When the task requires an external action or a live lookup, an agent tool may fit—but only if its inputs, permissions, and failure handling are controlled. Evaluation provides evidence about performance; it does not guarantee every output is correct.

**Learn:** [AI-103 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103) · [Microsoft Foundry documentation](https://learn.microsoft.com/en-us/azure/ai-foundry/) · [Azure AI Search documentation](https://learn.microsoft.com/en-us/azure/search/)

## 3. Implement computer vision solutions (10–15%)

### What to know

- Distinguish generating or editing images/video from understanding existing visual content.
- Work with multimodal inputs for captions, visual question answering, descriptions, object/region identification, and video-segment analysis.
- Understand Content Understanding workflows and the use of visual information in downstream applications.
- Apply safety and policy controls to generated or analyzed visual content, including risks from text embedded in images.

### How to reason about a choice

Choose generation/editing capabilities when the requirement is to create or alter media; choose visual understanding when the requirement is to interpret media that already exists. Ground answers about an image in its visible evidence rather than assuming facts that are not shown. Consider safety, accessibility, and policy requirements in addition to model capability.

**Learn:** [Azure AI Vision documentation](https://learn.microsoft.com/en-us/azure/cognitive-services/computer-vision/) · [Azure AI Video Indexer documentation](https://learn.microsoft.com/en-us/azure/azure-video-indexer/) · [AI-103 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103)

## 4. Implement text analysis solutions (10–15%)

### What to know

- Extract entities, topics, summaries, and structured outputs.
- Analyze sentiment, tone, sensitive content, and safety-related signals.
- Select an appropriate translation approach for the application’s language and quality needs.
- Integrate speech-to-text, text-to-speech, custom speech, audio understanding, and speech translation into conversational or agent workflows.

### How to reason about a choice

Start from the output the application needs: a structured extraction, a classification, a translation, or an audio conversion. Use a task-specific capability when it directly matches the requirement; use a generative approach when flexible reasoning or output composition is required, and validate the output against the application’s accuracy and safety needs.

**Learn:** [Azure AI Speech documentation](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/) · [Azure AI services documentation](https://learn.microsoft.com/en-us/azure/ai-services/) · [AI-103 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103)

## 5. Implement information extraction solutions (10–15%)

### What to know

- Ingest and index documents and other supported content for retrieval and grounding.
- Distinguish keyword, semantic, vector, and hybrid search approaches and understand their role in retrieval.
- Enrich content with built-in or custom skills, including text, image, layout, and OCR-related processing.
- Extract document fields by combining OCR, layout analysis, and extraction.
- Produce structured or Markdown representations with Content Understanding for downstream applications.

### How to reason about a choice

For document extraction, preserve layout and field context when the task depends on where information appears; OCR alone may not supply the required structure. For question answering over a corpus, indexing and retrieval help find relevant evidence; the retrieval method should match the data and relevance needs. Keep extracted answers traceable to their source when grounding matters.

**Learn:** [Azure AI Document Intelligence documentation](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/) · [Azure AI Search documentation](https://learn.microsoft.com/en-us/azure/search/) · [AI-103 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103)

## Practice and final checks

- Use the [AI-103 practice assessment](https://aka.ms/AI103-PA) to identify weak objectives.
- Use the [exam sandbox](https://aka.ms/examdemo) to get familiar with the exam interface.
- For each missed practice item, identify the objective it tests, look up the relevant Microsoft Learn documentation, and write a short explanation in your own words.
- Confirm the latest objective version and exam logistics on the official [AI-103 certification page](https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-apps-and-agents-developer-associate).
