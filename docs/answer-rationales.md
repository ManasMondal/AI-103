# Answer rationales (concept-level)

Why each practice answer key is (or is not) right. Q-numbers refer to the ExamTopics PDFs in `ref-questions-answers/`, whose keys are unverified. Questions are paraphrased, not copied. Confidence: **confirmed** (a Learn page I read supports the key), **plausible** (consistent with Learn but not fully confirmed), **disputed** (key conflicts with Learn or the community vote is split).

Domains follow `exam-domain-map.md`.

## D1 Plan and manage an Azure AI solution

### Q1 Model deployment for a consistent, EU-bound, bursty workload (case study) - confirmed (deployment type), plausible (version policy)
- Key: deployment type **Standard**; version policy **Opt out of automatic model version upgrades**.
- Deployment type: three constraints decide it. (1) Data must stay in the EU, so **Global** types are out (Learn: Global types "may be processed in any Azure region"). (2) No reserved throughput, so **Global Provisioned** is out (reserved PTU billing). (3) Standard is pay-per-token and processes "within the customer-specified Azure geography", and Project1 is in an EU region. The option list has no Data Zone type, so Standard is the only fit.
- Version policy: the three choices are *Opt out of automatic model version upgrades*, *Once the current version expires*, and *Upgrade once new default version becomes available*. Only opt-out never moves the deployment to a new version on its own, which is what "must remain consistent" asks for.
- Caveat: "Once the current version expires" also keeps the version until retirement, so the key is the strictest reading, not the only defensible one. With opt-out, the deployment stops accepting requests after retirement, so you must upgrade manually before then.
- Exam tip: "data stays in the EU" rules out anything labelled Global. "No reserved capacity" rules out anything Provisioned.
- Learn: [Deployment types](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/deployment-types), [Model versions](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-versions)

### Q2 Protect the agent from hidden instructions in product-sheet images (case study) - disputed
- Key: **Prompt Shields** (community vote was about 54% B vs 46% C, PII Detection).
- The question asks for one control, but the case lists two security requirements that map to two different controls:
  - "Protected from malicious instructions hidden in images/documents" maps to **Prompt Shields** (document / indirect attacks: hidden instructions that try to hijack the model session).
  - "Never reveal customer information, even if a customer document lands in storage1" maps to the **PII filter**, which scans *model output* for personal data and can annotate or block it.
- Why B is the keyed answer: "malicious instructions" is the more distinctive phrase and Prompt Shields is the control named for it. Self-harm and violence filters (A, D) classify harm categories and map to neither requirement.
- Why C is a real contender: the PII filter directly satisfies the "never reveal customer information" requirement, and it is also applicable to agents. The vote split reflects this, and I cannot settle it from Learn alone.
- Limits worth knowing: Prompt Shields analyse *text*. Text hidden in an image only reaches them if it is extracted first. The PII filter is Preview. Document-attack detection is **off by default** and must be enabled in the guardrail (user-prompt attack detection is on by default).
- Exam tip: map each requirement keyword to one control. "Hidden/injected instructions" = Prompt Shields. "Must not reveal personal data" = PII filter. If the question asks for one and the case names both, look for the keyword in the question's own sentence.
- Learn: [Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection), [Guardrails overview](https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview), [PII filter](https://learn.microsoft.com/azure/foundry/openai/concepts/content-filter-personal-information)

### Q3 Central credentials for Azure AI Search across agents - confirmed
- Key: **add a connection** (project connection) to the Search resource. Community vote 100% C.
- Why: Learn defines connections as the way to "authenticate to Microsoft and other resources within your Foundry projects". A connection is created once at project level (Manage > Project details > Connected resources > Add connection > Foundry IQ / Azure AI Search, choosing key or Entra auth), and agents in the project use it, so credentials are managed in one place. Foundry keeps connection secrets in a managed Key Vault (or your own via a Key Vault connection).
- Why the others fail: RBAC (A) controls who may call the Search service, not where the project stores its credentials. Disabling key-based access (B) removes an auth method but gives agents no central credential store. A managed private endpoint (D) is network isolation only.
- Side facts: creating a connection needs Foundry Project Manager / Account Owner / Owner or Contributor. The **Foundry User** role can *use* connections but not add them. Max 120 connections per project. Key-based auth is not supported with a private virtual network, so use project managed identity there.
- Exam tip: "centrally manage credentials for a resource across agents in a project" = project connection.
- Learn: [Add a new connection to your project](https://learn.microsoft.com/azure/foundry/how-to/connections-add), [Connect an Azure AI Search index to agents](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

### Q4 LangChain plus OpenTelemetry tracing (hotspot) - confirmed
- Key: No / Yes / No.
- Statement 1 (LangChain service appears in Traces with no tracer configured): **No**. Nothing is emitted unless you create `AzureAIOpenTelemetryTracer` and attach it (`callbacks=[tracer]` or `.with_config`), or call `enable_auto_tracing()` (which is itself configuration).
- Statement 2 (different `OTEL_SERVICE_NAME` values separate services in App Insights): **Yes**. Learn: use the OpenTelemetry service name to tell apps apart in one Application Insights resource; it surfaces as `cloud_RoleName` (Cloud Role Name), which you can filter on. Caveat: for *hosted* agents the platform fixes `service.name` to the agent name and ignores `OTEL_SERVICE_NAME`. The statement is about separate services, so Yes holds.
- Statement 3 (`enable_content_recording=False` still captures prompts and tool data): **No**. It redacts message content, tool-call arguments, agent finish output and retriever queries. Constructor default is True; `enable_auto_tracing()` defaults to False.
- Exam tip: content recording off = redacted. No tracer attached = no spans. Service name = Cloud Role Name for separating apps.
- Learn: [Trace LangChain and LangGraph apps](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-traces), [Service name in trace data](https://learn.microsoft.com/azure/foundry-classic/how-to/develop/trace-agents-sdk#using-service-name-in-trace-data), [Cloud Role Name in Application Insights](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-configuration#set-the-cloud-role-name-and-the-cloud-role-instance)

### Q8 Image moderation in agent runs with blob URLs (hotspot) - disputed
- Key: guardrails on **User input, Output, Tool response and Tool call with Action = Block**; storage access via a **system-assigned managed identity with Storage Blob Data Reader**.
- Guardrails half - confirmed. Learn lists four intervention points (user input, tool call, tool response, output; tool call and tool response are Preview and agents-only). The question asks to *prevent* harmful content, which needs a blocking action. For agents the only applicable action is **Annotate and block** (Learn's action table marks plain Annotate as not applicable to agents), so the two "Annotate" options cannot be right. The block-only-on-tool-call option covers one point and misses user input, tool response (the blob URL / image coming back from the ticketing tool) and the final output. The four-point Block option is the complete one. Caveat: tool call/response controls only work for tools that support moderation (Foundry IQ, Azure Functions, OpenAPI, SharePoint, Fabric, Bing, Browser Automation), and each point adds roughly 50-100 ms.
- Storage half - disputed. The option set: account access keys; user-assigned identity with Storage *Queue* Data Contributor; system-assigned identity with Storage Blob Data *Reader*; system-assigned identity with Storage Blob Data *Contributor*. Keys fail "least privilege/keyless". Queue Data Contributor is the wrong data plane (queues, not blobs). Between Reader and Contributor, least privilege favours Reader, and that is the key. But the Content Safety quickstart says: enable the Content Safety resource's system-assigned identity and assign **Storage Blob Data Contributor or Owner**, and "only Storage Blob Data Contributor or Storage Blob Data Owner are valid roles to proceed". Other services (Document Intelligence, AI Search indexers) document Reader for blob reads, which is probably where the key's logic comes from.
- So: system-assigned managed identity is solid; Reader vs Contributor is the contested bit. If the exam follows the Content Safety quickstart, the answer is Contributor. I would not trust the key here without testing.
- Exam tip: "prevent" = block, not annotate. "Least privilege for blob read" normally = Storage Blob Data Reader, but Content Safety blob URLs are the documented exception.
- Learn: [Intervention points](https://learn.microsoft.com/azure/foundry/guardrails/intervention-points), [Guardrails overview](https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview), [Analyze image content](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-image)

## D2 Implement generative AI and agentic solutions

### Q13 RBAC role for developers getting HTTP 403 on inference (v1 API + DefaultAzureCredential) - confirmed for the key, with a nuance
- Key: **B. Cognitive Services OpenAI User**. Community vote 100% B.
- Why it fits: the app calls a *model deployment* through the Azure OpenAI v1 API. The built-in role definition says "Read access to view files, models, deployments. The ability to create completion and embedding calls", and its data actions cover chat completions, completions, embeddings, `responses/*`, assistants, image generation and realtime. It has no write or key-management data actions, so it is narrow. That matches "least privilege".
- Why the 403 happens after `az login`: authentication succeeded (the token is valid) but authorisation failed. The identity has no data-plane role on the resource. Learn: Owner and Contributor "don't provide access via Microsoft Entra ID" for inference, because they are control-plane roles.
- Why the others fail: **Contributor (C)** is a management-plane role with no inference data actions, and it is far too broad. **Cognitive Services Data Reader (D)** grants only `Microsoft.CognitiveServices/*/read` data actions, so it cannot create completions. **Cognitive Services User (A)** does work (see nuance) but grants all `Microsoft.CognitiveServices/*` data actions plus key listing, which is broader than OpenAI User.
- Nuance: Learn's "Configure keyless authentication" page for Foundry Models says developers need **Cognitive Services User** for inference, and states "Cognitive Services OpenAI User grants only access to OpenAI models". So for Foundry model deployments that are not Azure OpenAI models (for example partner models via the MaaS data action), OpenAI User is not enough. This question says Azure OpenAI v1 API, so B is the least-privilege fit. If the question said "any Foundry model deployment", A would be the better answer.
- Exam tip: 403 after a successful sign-in = missing data-plane role. OpenAI-only inference, least privilege = Cognitive Services OpenAI User. Any Foundry model = Cognitive Services User. Owner/Contributor never grant inference.
- Learn: [Configure keyless auth with Entra ID](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id), [Azure built-in roles for AI + machine learning](https://learn.microsoft.com/azure/role-based-access-control/built-in-roles/ai-machine-learning)

### Q14 Forcing an agent to call its MCP knowledge-base tool on every run - plausible (disputed A vs D)
- Key: **A. `tool_choice` = "required"** (printed in the exam as `tool_choice={"required"}`). Community vote about 58% A, 42% D.
- The problem: some runs answer from the base model without calling the knowledge base, so there are no grounded citations. The default `tool_choice` is `auto`, which lets the model decide whether to call a tool. That is the cause.
- Why A: Learn defines `required` as "the model must call one or more tools" and says "If you need deterministic behavior, set `tool_choice` to `required`." The scenario has one tool (the MCP knowledge-base tool), so forcing "some tool" forces that tool.
- Why not B: `auto` is the default and is the behaviour causing the problem.
- Why not C: `{"type": "knowledge_base"}` is not a valid tool-choice type. A knowledge base is exposed as an MCP tool (Learn: the platform creates an MCP connection and the one tool is `knowledge_base_retrieve`), so there is no `knowledge_base` choice type.
- Why D is the rival: `{"type": "mcp"}` does exist as a tool-choice type ("force the model to call a specific tool on a remote MCP server"). But Learn's Responses reference lists `server_label` as a **required** field for it, and option D omits it. The exam code also uses the classic threads/runs API, where I could not confirm MCP is accepted as a forced type. So D is plausible only if the exam ignores `server_label`.
- Caveats: (1) `{"required"}` is a Python set, not a string, so treat it as the string `"required"`. (2) `required` only forces *a* tool. With several tools attached it would not pin the MCP one, and you would use the specific-tool form instead. (3) The code is the classic `agents.runs.create_and_process(thread_id, agent_id)` pattern. This repo uses azure-ai-projects 2.x with `responses.create`, where `tool_choice` is a normal parameter.
- Exam tip: "force a tool call every time" = `tool_choice="required"`. "Force this specific tool" = the typed form with its identifier (MCP also needs `server_label`).
- Learn: [Tool best practices (tool_choice)](https://learn.microsoft.com/azure/foundry/agents/concepts/tool-best-practice#improve-tool-calling-reliability), [Foundry REST reference (ToolChoiceMCP, allowed_tools)](https://learn.microsoft.com/rest/api/microsoft-foundry/aiproject#components), [Add tools to an agent (knowledge base as MCP tool)](https://learn.microsoft.com/azure/azure-arc/agents-tools-foundry-local/add-agent-tools#add-a-knowledge-base-to-an-agent)

### Q15 Which observability signal for each agent issue (drag-drop) - confirmed
- Key: "answers unsupported by retrieved documents" = **Groundedness evaluation metrics**; "responses flagged for policy violations" = **Risk and safety metrics**.
- Signals offered: Groundedness evaluation metrics, Latency breakdown traces, Risk and safety metrics, Token usage analytics. Each may be used once, more than once, or not at all.
- Issue 1 (unsupported by retrieved documents): this is the definition of a groundedness failure. Learn's RAG evaluator list says Groundedness "measures how grounded the response is in the retrieved context" (a 1-5 model-judged score), and a Groundedness Pro (preview) variant gives a pass/fail via Content Safety. Retrieval and Relevance evaluators answer different questions (did we retrieve the right thing, does the answer address the query).
- Issue 2 (flagged for policy violations): Learn groups Hate and Unfairness, Sexual, Violence, Self-Harm, Protected Materials, Indirect Attack, and others under **Risk and safety evaluators**. A response flagged for policy is a safety-category question, so risk and safety metrics fit.
- Why the other two are distractors: latency breakdown traces show where time goes in a run, and token usage analytics show cost and consumption. Neither says whether an answer is supported or safe.
- Exam tip: "unsupported / hallucinated / not in the retrieved context" = groundedness. "Harmful / policy / jailbreak / protected material" = risk and safety. "Slow" = latency traces. "Costly" = token usage.
- Learn: [Built-in evaluators reference](https://learn.microsoft.com/azure/foundry/concepts/built-in-evaluators), [Risk and safety evaluators](https://learn.microsoft.com/azure/foundry/concepts/evaluation-evaluators/risk-safety-evaluators)

### Q16 Getting an OpenAPI tool to send a connection-stored key automatically - confirmed
- Key: **C. an API key security scheme**. Community vote 100% C.
- Why: Learn's "Authenticate with API key" steps say to (1) put a `securitySchemes` entry of `type: apiKey` in the spec (with `name` = the header name, `in: header`), (2) add a `security` section that references it, (3) **remove any parameter in the spec that carries the key**, because the key "is stored and passed through a connection", and (4) create a project connection whose key field matches the scheme's `name`. When the tool is invoked, Foundry reads the key from the connection and adds the header. So the thing you configure *in the spec* is the API key security scheme.
- Why not A (a header parameter on each operation): this is the exact thing Learn says to remove. The model would then have to supply the key itself, and the secret would pass through the prompt/tool arguments instead of being injected from the connection.
- Why not B (an Azure Key Vault connection): a Key Vault connection is a project-level setting for where Foundry stores its connection secrets (only one per Foundry resource). It is not something you configure in the OpenAPI spec and does not make the tool send a header.
- Why not D (Bearer token scheme): the service wants a key in a *header* (apiKey in header). Bearer is the `http` scheme for `Authorization: Bearer ...` tokens, a different scheme.
- Limit worth knowing: only one API key security scheme per OpenAPI tool. If the API needs several, create several tools. If you regenerate the key, update the connection.
- Exam tip: "key from a connection added automatically to an OpenAPI tool" = `securitySchemes` of type `apiKey` + a matching connection, and no key parameters in the operations.
- Learn: [Connect agents to OpenAPI tools: Authenticate with API key](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi#authenticate-with-api-key)

### Q6 Python client with managed identity and the Responses API (hotspot) - confirmed (credential), confirmed (create), plausible (why not compact)
- Key: `credential = DefaultAzureCredential()`, then `openai_client.responses.create(...)`.
- Credential: Learn (azure-ai-projects 2.12.0) says "Entra ID is the only authentication method currently supported by the client", and its samples build `AIProjectClient(endpoint=..., credential=DefaultAzureCredential())`. So `AzureKeyCredential` cannot work with `AIProjectClient`. `ClientSecretCredential` is Entra, but it authenticates a service principal with a client secret, not a managed identity. `DefaultAzureCredential` tries managed identity in Azure and falls back to your `az login` session locally. For a *user-assigned* managed identity you must configure the credential to select it explicitly (Learn: Azure OpenAI starter kit).
- Method: `project_client.get_openai_client()` returns an authenticated OpenAI client, and `client.responses.create(model=..., input=...)` sends a prompt (Learn's sample code and Q&A use exactly this). The `model` value is the deployment name. `retrieve` fetches an existing response by ID, so it does not send a prompt. I did not find a Learn page describing `responses.compact`, so I can't say from Learn what it does.
- Endpoint format in the question (`https://<resource>.services.ai.azure.com/api/projects/<project>`) matches Learn's project endpoint format.
- Exam tip: keyless Python = `DefaultAzureCredential` (never a key or secret credential). Project client then `get_openai_client()` then `responses.create`. The repo's own rule is the same (CLAUDE.md: keyless auth only).
- Learn: [azure-ai-projects client library](https://learn.microsoft.com/python/api/overview/azure/ai-projects-readme?view=azure-python#key-concepts), [Configure keyless auth with Entra ID](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id), [Azure OpenAI starter kit (managed identity note)](https://learn.microsoft.com/azure/developer/ai/get-started-azure-openai-starter-kit)

### Q7 Power Fx in a Foundry workflow (hotspot) - confirmed
- Key: condition `Not(IsBlank(Local.Var01))`; message `{Upper(Local.Var01)}`.
- Condition: the requirement is "Var01 contains a value", so you need the *negation* of a blank test. `IsBlank(Local.Var01)` alone returns true when the variable is **empty**, the opposite of what is wanted. `IsEmpty` is for **tables** ("tests whether a table contains any records"), not text. `IsBlank` tests for a blank value *or an empty string*, so it also catches a user who just presses Enter. `Not(IsBlank(...))` is true only when there is something there.
- Message: variables saved from an Ask a question node live in the `Local.` scope. Learn's troubleshooting table: use `System.` for system variables and `Local.` for local variables, or you get "Name isn't valid". So `{Upper(Var01)}` fails. `{Local.Var01}` returns the text unchanged (not uppercase). Learn's own worked example is `{Upper(Local.Var01)}` in a Send message action.
- The curly braces mean the expression is evaluated inside the message text.
- Exam tip: scope prefix always (`Local.`/`System.`); `IsBlank` for text, `IsEmpty` for tables; "has a value" = `Not(IsBlank(x))`.
- Learn: [Build a workflow in Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/workflow), [IsBlank and IsEmpty](https://learn.microsoft.com/en-us/power-platform/power-fx/reference/function-isblank-isempty)

### Q9 Orchestrating three agents deterministically with minimal effort - confirmed (for the exam wording), with a currency warning
- Key: **A. a workflow**. Community vote 100% A.
- The three agents (from the table image): TriageAgent classifies requests, PolicyAgent answers policy questions by searching internal content, and ActionAgent creates or updates tickets by calling an HTTP API.
- Why a workflow: the requirement is a "deterministic, step-based process" with "conditional branching and shared state across the agents", plus an optional ticket action, and "minimise development effort". Learn: workflows are for "orchestrating multiple agents in a repeatable process", "add[ing] branching logic (for example, if/else) and variable handling without writing code", and human-in-the-loop steps. Variables carry the shared state; if/else gives the branching.
- Why not the others: group chat (B-ish, "multi-agent group chat session" in the options) passes control dynamically based on context, which is not deterministic. Threads and runs without a workflow, or separate agent runs coordinated in application code, both work but need custom code, so they miss "minimise development effort".
- Currency warning: the Learn workflow page now says **Microsoft Foundry retires workflows on 1 December 2026**. The visual designer and in-portal execution stop after that date. Replacement is Microsoft Agent Framework (recommended), Azure Logic Apps, or A2A. Today's date is 15 December 2026, so visual workflows are already past retirement, which matters for the real-world answer, not for the exam key. The exam wording still describes workflows as the right design.
- Exam tip: "deterministic, step-based, branching, shared state, low effort" = workflow. "Dynamic, context-driven handoff" = group chat.
- Learn: [Build a workflow in Microsoft Foundry (Preview)](https://learn.microsoft.com/azure/foundry/agents/concepts/workflow), [Migration guide in the same page](https://learn.microsoft.com/azure/foundry/agents/concepts/workflow#migration-guide)

### Q11 Pausing a YAML workflow for human approval (hotspot) - confirmed in concept
- Key: approval step `type: ask_question`; refund step `condition: approval == "approved"`.
- Step type: Learn's pattern table lists "Human in the loop" as "asks the user a question and awaits user input to proceed", used for approval requests during execution. The declarative Agent Framework docs define the `Question` action as the human-in-the-loop action that "asks the user a question and stores the response". So `ask_question` is the right step type. `basic_chat` doesn't pause to store an answer, and `data_transformation` only reshapes values. Neither waits for a person.
- Condition: the refund must run only after approval, so it must test the stored answer. `approval == "approved"` does that. `true` always runs the refund. `propose_refund.output != null` only checks that a proposal exists, not that a human approved it.
- Caveat on schema: Learn's declarative YAML examples name the stored variable with `property:` on a Question action. The exam's exact keys may follow an older schema, so treat the step type as the concept, not a literal copy of the syntax.
- Currency: the workflow designer retires 1 December 2026. The declarative Agent Framework YAML is the replacement path (see Q9), and the same concept carries over.
- Exam tip: "pause for a person" = a question or approval step. "Continue only if approved" = a condition on the stored answer.
- Learn: [Declarative workflows (Agent Framework)](https://learn.microsoft.com/agent-framework/workflows/declarative), [Add a human-in-the-loop approval step](https://learn.microsoft.com/azure/foundry/agents/how-to/add-human-in-the-loop), [Workflow patterns](https://learn.microsoft.com/azure/foundry/agents/concepts/workflow)

## D4 Text analysis and speech

### Q10 `project` property for custom speech REST calls - confirmed
- Key: **B. the custom speech project ID**. Community vote 100% B.
- Why: the Speech to text REST API has a `project` property for custom speech. Learn: "you need to set the `project` property to the ID of your custom speech project" and, in an Important box, "The project ID for custom speech isn't the same as the ID of the Microsoft Foundry project." The error "project ID is invalid" appears when you pass the wrong kind of ID.
- Where to find it: sign in to the Foundry portal, Fine-tuning > AI Service fine-tuning, select the custom model, and read the GUID in the browser URL (`.../customspeech/<project-id>/...`). In Speech Studio it is the GUID in the project's URL.
- Why the others fail: A (the project URL) and D (the custom speech endpoint URL) are URLs, not the ID property value; the endpoint URL is what the agent calls for recognition, not what goes in `project`. C (the project ID) is ambiguous on purpose: it reads like the Foundry project ID, which Learn says is not the same thing.
- Exam tip: "custom speech" has its own project, separate from the Foundry project. The REST `project` property = custom speech project ID (a GUID from the URL).
- Learn: [Get the project ID for the REST API](https://learn.microsoft.com/azure/ai-services/speech-service/how-to-custom-speech-create-project#get-the-project-id-for-the-rest-api)

### Q12 What happens when a custom speech model expires - confirmed
- Key: **C. requests fall back to the most recent base model for the same locale.** Community vote about 89% C, 11% A.
- Why: Learn's lifecycle page has a table by transcription route. For a **custom endpoint** (real-time recognition, which is what the agent uses), an expired model means "speech recognition requests fall back to the most recent base model for the same locale. You get results, but recognition might not accurately transcribe your domain data." The fix is to update the endpoint's model, which can be done "without downtime".
- Why A is the trap: "requests fail with a 4xx error" is true for **batch transcription** with an expired model, not for a custom endpoint. The question says real-time recognition through a custom endpoint, so A is the wrong route. This is exactly the split in the community vote.
- Why B and D are wrong: requests do not keep using the expired model (it is "no longer available for transcription"), and Learn does not say the custom model is deleted automatically on expiry.
- Timeline facts: transcription with a custom model is available for two years after the quarter in which you created it (quarters end 15 Jan, 15 Apr, 15 Jul, 15 Oct). Training from a base model is available for one year after the base model's quarter. You can read a custom model's expiry date in Speech Studio (Expiration column) or the `transcriptionDateTime` property from the CLI/REST.
- Side fact: the optional `SRModel` property in a final recognition result shows `base` after fallback.
- Exam tip: split the answer by route. Custom endpoint expired = fall back to base. Batch expired = 4xx.
- Learn: [Custom speech model lifecycle](https://learn.microsoft.com/azure/ai-services/speech-service/how-to-custom-speech-model-and-endpoint-lifecycle#what-to-do-when-a-model-expires)

## D5 Information extraction

### Q5 Content Understanding pipelines (drag-drop) - confirmed
- Key: Pipeline1 **single-file task, standard mode**; Pipeline2 **multi-file task, pro mode**.
- Why Pipeline2 is pro: Learn says pro mode "adds reasoning, support for multiple input documents, and the ability to configure an external knowledge base for linking, enrichment, and validation", and names "validating results across documents" as a problem it addresses. That is cross-document validation with multi-step reasoning and reference data.
- Why Pipeline1 is standard + single-file: standard is the default mode for all analyzers, and a standalone PDF invoice needs no cross-document reasoning. Single-file with standard is the simplest, lowest-overhead pairing, which fits "cost-effective, high-volume".
- Why the other combinations fail: "pro" for Pipeline1 adds reasoning it doesn't need. "Multi-file" for Pipeline1 is wrong because each invoice is standalone. "Single-file" for Pipeline2 can't validate across documents. Mixed options such as "single-file, pro" or "multi-file, standard" are the distractors, because multi-file and reasoning come together in pro mode.
- Caveat on cost: I could not find a Learn page that states pro mode is more expensive. Current pricing is metered by content extraction plus contextualization tokens (standard vs advanced), not by "standard vs pro" labels, so "cost-effective" rests on standard being the default and simpler path rather than a published price comparison.
- Currency warning: "standard/pro mode" is the 2025-05-01-preview terminology. Newer Learn pages (API 2025-11-01 GA, 2026-06-01-preview) talk about analyzers, workflow families (`standard`, `advanced`, `agentic`) and contextualization. The exam item uses the older terms, so know both.
- Where the options came from: the "single-file task / multi-file task" and "standard / pro mode" choices were in the Content Understanding experience of **Foundry (classic)**, added with the 2025-05-01-preview. That experience is retired (Learn: Foundry (classic) deprecated 15 July 2026). Today the entry points are Content Understanding Studio (GA 2025-11-01 and 2026-06-01-preview; custom analyzers, data labeling) and the Content Understanding playground in Foundry (new) (2026-06-01-preview; partial prebuilt set, no custom analyzer creation). I could not confirm from Learn whether either still shows a pro-mode toggle.
- Confidence: confirmed for the pairing, plausible for the cost rationale.
- Learn: [Content Understanding Studio and Foundry](https://learn.microsoft.com/azure/ai-services/content-understanding/foundry-vs-content-understanding-studio)
- Exam tip: "cross-document", "multi-step reasoning" or "reference data / knowledge base" means pro, multi-file. "Standalone document, high volume, cheap" means standard, single-file.
- Learn: [What's new in Content Understanding (pro mode)](https://learn.microsoft.com/azure/ai-services/content-understanding/whats-new#may-2025), [Pricing](https://learn.microsoft.com/azure/ai-services/content-understanding/pricing-explainer)

---
Covered so far: Q1-Q16. Not yet covered: Q17-Q161. Entries are grouped by domain, so Q-numbers are not in strict order.
