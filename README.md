# LiteLLM | Routing, APIs and Evaluation

Pinned version: `1.116.0`

Mock-supported or local examples; provider-specific live behavior is not asserted. 127 exercised local and fixture paths, 44 endpoint families reviewed; no real provider calls.

[Open notebook](./litellm-routing-apis-and-evaluation.ipynb) · [Kaggle notebook (with verified outputs)](https://www.kaggle.com/code/syedasimalishah/litellm-routing-apis-and-evaluation) · [Downloadable HTML tree](./api-tree.html) · [13-library hub](https://github.com/asimali004/ai-engineering-api-notebooks)

[![LiteLLM API tree — click to explore](api-tree-preview.svg)](https://asimali004.github.io/ai-engineering-api-notebooks/litellm.html)

**[Launch the interactive API map](https://asimali004.github.io/ai-engineering-api-notebooks/litellm.html)** — expand branches, search sections and inspect the learning tree.

## Repository guide

- Notebook: unchanged, cross-linked source from the public hub.
- `api-tree.html`: original standalone interactive navigation, open locally in a browser.
- `project.py`: independent executable practical project.
- `test_project.py`: regression and integration tests.
- `requirements.txt`: tested runtime dependency pins.

Release evidence: the original notebook was successfully run on Kaggle CPU. The project is separately validated in a fresh cloud Python environment. The navigation below indexes selected topics, not exhaustive execution of all branches.

## Practical project: BudgetBridge

A model gateway meets an outage and a spending cap. BudgetBridge reserves a conservative fictional amount for every possible attempt before making a call, invokes the actual LiteLLM Router with a bounded rate-limit fallback, verifies structured fixture output, and refuses a costly request before it enters the router. It independently tests real OpenAI-compatible serialization and parsing through an in-memory HTTPX2 transport.

**What is real:** policy logic, pinned LiteLLM Router fallback execution, synthetic per-token price registration/calculation, and in-memory adapter parsing. **What is simulated:** input/output token envelopes, model responses, outages, and rates. The gateway never uses a live provider and does not estimate actual bills. The adapter contract probe is free and separate from budget accounting.

~~~mermaid
flowchart LR
  A[Request and token envelope] --> B{Reserve all possible route attempts}
  B -->|Too expensive| D[Denied before dispatch]
  B -->|Within budget| C[LiteLLM Router]
  C -->|Primary success| E[Normalized response]
  C -->|Rate limit| F[One local fallback]
  F --> E
  E --> G[Audit ledger]
~~~

### Run locally

Python 3.12 recommended. Free package downloads are needed only at first setup.

~~~bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python project.py --budget 200
python -m unittest -v
~~~

### Verified reference run

The fixture budget was 200 microdollars. Reservations totalled 156, leaving 44. Three requests were accepted (economy, backup after mocked rate limit, structured), and the expensive request was denied before dispatch. Native adapter response was `adapter-local`. Five independent unittest methods passed, including exact budget boundary, both routes failing with one reservation, no double-counting, deterministic rerun and invalid inputs. Zero socket connection attempts or real charges. Budget amounts are original fictional teaching values, not provider rates. This is a single-process educational simulator, not a production gateway, distributed limiter or billing implementation.

**Suggested extensions:** add a tenant budget ledger; persist reservation and settlement separately; then test failure cases with explicit cancellation policies. Keep credentials absent and fixtures isolated.

## Expand the notebook API tree

<details>
<summary><strong>Setup and unified model interface</strong> (8 direct children)</summary>

- <code>Setup</code> (section Cell 3) — If the notebook is interrupted before its final networking-guard restore, restart the dedicated kernel before unrelated work. The ledger reports local invocation or fixture-backed response contracts, not full endpoint semantics.
<details>
<summary><strong>Setup: block outbound calls before import</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (4 direct children)</summary>

- <code>reload_beta_headers_config</code> (section 1) — litellm.anthropic_beta_headers_manager.reload_beta_headers_config appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>is_offline_mode</code> (section 1) — litellm.litellm_core_utils.offline_mode.is_offline_mode appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>get_unsupported_headers</code> (section 1) — litellm.anthropic_beta_headers_manager.get_unsupported_headers appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>telemetry</code> (section 1) — litellm.telemetry appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Unified chat completion interface</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>completion</code> (section 2) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Switch provider names, keep response contract</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>completion</code> (section 3) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Streaming and chunk assembly</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>completion</code> (section 4) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Async completion and bounded concurrency</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>acompletion</code> (section 5) — litellm.acompletion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Structured outputs: validate the contract</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>completion</code> (section 6) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Tools: controlled execution and structured history</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (3 direct children)</summary>

- <code>ModelResponse</code> (section 7) — litellm.ModelResponse appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>completion</code> (section 7) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>choices</code> (section 7) — litellm.ModelResponse.choices appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>


</details>

<details>
<summary><strong>Resilience, Router and endpoint contracts</strong> (5 direct children)</summary>

<details>
<summary><strong>Error mapping and safe fallback</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (3 direct children)</summary>

- <code>completion</code> (section 8) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>RateLimitError</code> (section 8) — litellm.RateLimitError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>APIConnectionError</code> (section 8) — litellm.APIConnectionError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Router with named model group</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>Router</code> (section 9) — litellm.Router appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>completion</code> (section 9) — litellm.Router.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Router async requests</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>acompletion</code> (section 10) — litellm.Router.acompletion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Embedding response contract</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>embedding</code> (section 11) — litellm.embedding appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Multimodal and audio/video endpoint shapes</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>completion</code> (section 12) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>


</details>

<details>
<summary><strong>Budgets, cache and capabilities</strong> (4 direct children)</summary>

- <code>Cost and token budgets without billing</code> (section 13) — A price estimate is distinct from actual provider charges. Use explicit fictional prices here to keep the calculation reproducible; don&#x27;t infer charges from mock usage.
- <code>Caching and privacy</code> (section 14) — Caching is not enabled in this notebook. Cache keys must include all behavior-changing inputs and security namespace; never mix tenants. Use a canonical deterministic key and demonstrate collision separation.
<details>
<summary><strong>Local capability and parameter introspection</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>model_cost</code> (section 15) — litellm.model_cost appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Local provider dispatch and supported parameters</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (5 direct children)</summary>

- <code>get_llm_provider</code> (section Cell 35) — litellm.get_llm_provider appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>get_model_info</code> (section Cell 35) — litellm.get_model_info appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>get_supported_openai_params</code> (section Cell 35) — litellm.get_supported_openai_params appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>supports_vision</code> (section Cell 35) — litellm.supports_vision appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>supports_function_calling</code> (section Cell 35) — litellm.supports_function_calling appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>


</details>

<details>
<summary><strong>Streaming, embeddings and output handling</strong> (7 direct children)</summary>

<details>
<summary><strong>Streaming utility and asynchronous iteration</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>stream_chunk_builder</code> (section Cell 37) — litellm.stream_chunk_builder appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>acompletion</code> (section Cell 37) — litellm.acompletion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Image generation mocks</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>image_generation</code> (section Cell 39) — litellm.image_generation appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Async embeddings and image generation</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>aembedding</code> (section Cell 41) — litellm.aembedding appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>aimage_generation</code> (section Cell 41) — litellm.aimage_generation appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

- <code>Bounded retries and fallback policy simulation</code> (section Cell 43) — A router can handle model groups and fallback policies, but an HTTP mock should not be mistaken for real outage behavior. Here an explicit local simulation tests fallback budget, errors, and deterministic ordering.
- <code>Routing configuration preview</code> (section Cell 45) — A gateway config should keep secrets out of source files; environment references are placeholders only. The config is printed, not written or applied.
- <code>Response handling: parse refusal and missing content</code> (section Cell 47) — Treat empty outputs and function calls differently from ordinary text. A portable library adapter should validate data before the business application consumes it.
- <code>CPU evaluation: monitor schema pass rate</code> (section Cell 49) — A local test suite should count parsing failures separately from task accuracy. These examples evaluate only our deterministic fixture strings.

</details>

<details>
<summary><strong>Responses, routing and exercises</strong> (7 direct children)</summary>

<details>
<summary><strong>Responses API: unified normalized response object</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>responses</code> (section Cell 51) — litellm.responses appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>aresponses</code> (section Cell 51) — litellm.aresponses appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Real normalized exception path with mock_response</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>completion</code> (section Cell 53) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>RateLimitError</code> (section Cell 53) — litellm.RateLimitError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Router behavior: fail over between model groups</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>Router</code> (section Cell 55) — litellm.Router appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>completion</code> (section Cell 55) — litellm.Router.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Exercise 1: unify provider output</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>completion</code> (section Cell 57) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

- <code>Exercise 2: local cost ceiling</code> (section Cell 59) — Task: compute projected spend from estimated request volume and stop above a fixed budget. Prices here are explicitly fictional.
- <code>Exercise 3: partial output filter</code> (section Cell 61) — Task: process partial streams while avoiding a false completion if content is missing. Return a status field and text for the UI.
- <code>Exercise 4: workload acceptance rules</code> (section Cell 63) — Task: decide whether a candidate adapter supports requested features based on the packaged metadata. Reject unsupported requests rather than silently stripping required functionality.

</details>

<details>
<summary><strong>Pricing, tokenizer and native provider APIs</strong> (5 direct children)</summary>

<details>
<summary><strong>Actual cost implementation: register fictional pricing</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (5 direct children)</summary>

- <code>register_model</code> (section Cell 65) — litellm.register_model appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>cost_per_token</code> (section Cell 65) — litellm.cost_per_token appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>ModelResponse</code> (section Cell 65) — litellm.ModelResponse appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>completion_cost</code> (section Cell 65) — litellm.completion_cost appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>get_max_tokens</code> (section Cell 65) — litellm.get_max_tokens appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Provider metadata: features and limits</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>supports_system_messages</code> (section Cell 67) — litellm.supports_system_messages appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Local tokenizer: no model downloads</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (4 direct children)</summary>

- <code>create_tokenizer</code> (section Cell 69) — litellm.create_tokenizer appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>encode</code> (section Cell 69) — litellm.encode appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>decode</code> (section Cell 69) — litellm.decode appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>token_counter</code> (section Cell 69) — litellm.token_counter appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Batch requests and retry API</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (3 direct children)</summary>

- <code>batch_completion</code> (section Cell 71) — litellm.batch_completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>completion_with_retries</code> (section Cell 71) — litellm.completion_with_retries appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>acompletion_with_retries</code> (section Cell 71) — litellm.acompletion_with_retries appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Native Anthropic Messages format</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>anthropic_messages</code> (section Cell 73) — litellm.anthropic_messages appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>


</details>

<details>
<summary><strong>Video, containers and retrieval</strong> (3 direct children)</summary>

<details>
<summary><strong>Video job fixture including status and async</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (3 direct children)</summary>

- <code>video_generation</code> (section Cell 75) — litellm.video_generation appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>video_status</code> (section Cell 75) — litellm.video_status appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>avideo_generation</code> (section Cell 75) — litellm.avideo_generation appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Container API lifecycle with fixture objects</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (4 direct children)</summary>

- <code>create_container</code> (section Cell 77) — litellm.create_container appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>list_containers</code> (section Cell 77) — litellm.list_containers appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>delete_container</code> (section Cell 77) — litellm.delete_container appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>retrieve_container</code> (section Cell 77) — litellm.retrieve_container appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Vector store search wrapper</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>search</code> (section Cell 79) — litellm.vector_stores.search appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>asearch</code> (section Cell 79) — litellm.vector_stores.asearch appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>


</details>

<details>
<summary><strong>Transport adapters and async</strong> (6 direct children)</summary>

<details>
<summary><strong>Real transport fixture: OpenAI SDK adapter</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>completion</code> (section Cell 81) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Adapter embeddings and actual stream serialization</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (3 direct children)</summary>

- <code>completion</code> (section Cell 83) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>embedding</code> (section Cell 83) — litellm.embedding appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>image_generation</code> (section Cell 83) — litellm.image_generation appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Adapter speech, transcription and moderation</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (3 direct children)</summary>

- <code>transcription</code> (section Cell 85) — litellm.transcription appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>speech</code> (section Cell 85) — litellm.speech appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>moderation</code> (section Cell 85) — litellm.moderation appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Adapter fine-tuning job lifecycle</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>create_fine_tuning_job</code> (section Cell 87) — litellm.create_fine_tuning_job appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Asynchronous real transport path</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (5 direct children)</summary>

- <code>acompletion</code> (section Cell 89) — litellm.acompletion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>aembedding</code> (section Cell 89) — litellm.aembedding appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>atranscription</code> (section Cell 89) — litellm.atranscription appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>aspeech</code> (section Cell 89) — litellm.aspeech appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>amoderation</code> (section Cell 89) — litellm.amoderation appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Provider adapter: Cohere-style rerank</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (4 direct children)</summary>

- <code>HTTPHandler</code> (section Cell 91) — litellm.llms.custom_httpx.http_handler.HTTPHandler appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>rerank</code> (section Cell 91) — litellm.rerank appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>AsyncHTTPHandler</code> (section Cell 91) — litellm.llms.custom_httpx.http_handler.AsyncHTTPHandler appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>arerank</code> (section Cell 91) — litellm.arerank appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>


</details>

<details>
<summary><strong>Router registries, cache and callbacks</strong> (6 direct children)</summary>

<details>
<summary><strong>Router introspection and a controlled model registry</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (5 direct children)</summary>

- <code>get_model_ids</code> (section Cell 93) — litellm.Router.get_model_ids appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>get_model_group_info</code> (section Cell 93) — litellm.Router.get_model_group_info appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>select</code> (section Cell 93) — litellm.Router.select appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>get_model_names</code> (section Cell 93) — litellm.Router.get_model_names appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>get_deployment</code> (section Cell 93) — litellm.Router.get_deployment appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Router upsert and delete only a scratch deployment</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (5 direct children)</summary>

- <code>Router</code> (section Cell 95) — litellm.Router appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>Deployment</code> (section Cell 95) — litellm.types.router.Deployment appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>upsert_deployment</code> (section Cell 95) — litellm.Router.upsert_deployment appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>delete_deployment</code> (section Cell 95) — litellm.Router.delete_deployment appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>LiteLLM_Params</code> (section Cell 95) — litellm.types.router.LiteLLM_Params appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Router embeddings and response surfaces</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (5 direct children)</summary>

- <code>Router</code> (section Cell 97) — litellm.Router appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>embedding</code> (section Cell 97) — litellm.Router.embedding appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>responses</code> (section Cell 97) — litellm.Router.responses appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>aembedding</code> (section Cell 97) — litellm.Router.aembedding appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>aresponses</code> (section Cell 97) — litellm.Router.aresponses appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Real LiteLLM local cache operations</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (4 direct children)</summary>

- <code>Cache</code> (section Cell 99) — litellm.caching.caching.Cache appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>get_cache_key</code> (section Cell 99) — litellm.caching.caching.Cache.get_cache_key appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>add_cache</code> (section Cell 99) — litellm.caching.caching.Cache.add_cache appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>get_cache</code> (section Cell 99) — litellm.caching.caching.Cache.get_cache appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

- <code>Safe callback instrumentation</code> (section Cell 101) — Callbacks can receive message and credential-bearing metadata; never log entire kwargs. The example implements a CustomLogger subclass that stores only counted events and normalized model names. Invoke its local callbacks directly to verify redaction.…
- <code>Coverage-oriented capstone: compare request contracts</code> (section Cell 103) — The end-to-end fixture transport recorded real path and body serialization. Build a small audit table with the method and endpoint only, no authorization headers or raw secret-bearing objects. This does not measure any actual paid model.

</details>

<details>
<summary><strong>Async mirrors, GenAI, and capstone</strong> (7 direct children)</summary>

<details>
<summary><strong>Async video and container management mirrors</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (5 direct children)</summary>

- <code>acreate_container</code> (section Cell 105) — litellm.acreate_container appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>alist_containers</code> (section Cell 105) — litellm.alist_containers appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>avideo_status</code> (section Cell 105) — litellm.avideo_status appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>adelete_container</code> (section Cell 105) — litellm.adelete_container appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>aretrieve_container</code> (section Cell 105) — litellm.aretrieve_container appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Google native GenAI interface</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>generate_content</code> (section Cell 107) — litellm.google_genai.generate_content appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>agenerate_content</code> (section Cell 107) — litellm.google_genai.agenerate_content appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Legacy text completions via transport</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>text_completion</code> (section Cell 109) — litellm.text_completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>atext_completion</code> (section Cell 109) — litellm.atext_completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Async local cache and scoped hit/miss</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>async_add_cache</code> (section Cell 111) — litellm.caching.caching.Cache.async_add_cache appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>async_get_cache</code> (section Cell 111) — litellm.caching.caching.Cache.async_get_cache appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Actual local callback registration</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>completion</code> (section Cell 113) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>callbacks</code> (section Cell 113) — litellm.callbacks appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

- <code>Mini capstone: model chooser with a hard local cost budget</code> (section Cell 115) — Build a deterministic planner from local capability flags and fictitious prices. A cheap route is accepted only when required features pass; no actual provider call is made in the selection. Verify that budget violation and unavailable feature each…
<details>
<summary><strong>Visual review: fixture economics and adapter coverage</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (2 direct children)</summary>

- <code>completion_cost</code> (section Cell 117) — litellm.completion_cost appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>ModelResponse</code> (section Cell 117) — litellm.ModelResponse appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>


</details>

<details>
<summary><strong>Expanded transport and lifecycle fixtures</strong> (7 direct children)</summary>

- <code>Expanded transport fixtures: files, batches, stores and image changes</code> (section Cell 120) — A single injected HTTP handler can exercise several provider request and response transformations. The six paths explored here were not supported through earlier client injection attempts, but the correct handler type or a scoped test replacement of the…
<details>
<summary><strong>Image edit and vector store via explicit HTTPHandler</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (5 direct children)</summary>

- <code>HTTPHandler</code> (section Cell 122) — litellm.llms.custom_httpx.http_handler.HTTPHandler appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>image_edit</code> (section Cell 122) — litellm.image_edit appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>create</code> (section Cell 122) — litellm.vector_stores.main.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>search</code> (section Cell 122) — litellm.vector_stores.main.search appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>create_file</code> (section Cell 122) — litellm.create_file appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Async image and vector-store lifecycle</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (5 direct children)</summary>

- <code>AsyncHTTPHandler</code> (section Cell 124) — litellm.llms.custom_httpx.http_handler.AsyncHTTPHandler appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>aimage_edit</code> (section Cell 124) — litellm.aimage_edit appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>asearch</code> (section Cell 124) — litellm.vector_stores.main.asearch appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>adelete</code> (section Cell 124) — litellm.vector_stores.main.adelete appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>acreate</code> (section Cell 124) — litellm.vector_stores.main.acreate appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Image variation: caller-provided session</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (4 direct children)</summary>

- <code>image_variation</code> (section Cell 126) — litellm.image_variation appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>aimage_variation</code> (section Cell 126) — litellm.aimage_variation appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>client_session</code> (section Cell 126) — litellm.client_session appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>aclient_session</code> (section Cell 126) — litellm.aclient_session appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>File and batch lifecycle: the pinned-version transport test</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (5 direct children)</summary>

- <code>create_file</code> (section Cell 128) — litellm.create_file appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>create_batch</code> (section Cell 128) — litellm.create_batch appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>file_delete</code> (section Cell 128) — litellm.file_delete appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>file_retrieve</code> (section Cell 128) — litellm.file_retrieve appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>file_content</code> (section Cell 128) — litellm.file_content appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Async file and batch lifecycle: isolated transport test</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (5 direct children)</summary>

- <code>acreate_file</code> (section Cell 130) — litellm.acreate_file appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>acreate_batch</code> (section Cell 130) — litellm.acreate_batch appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>afile_delete</code> (section Cell 130) — litellm.afile_delete appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>afile_retrieve</code> (section Cell 130) — litellm.afile_retrieve appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>afile_content</code> (section Cell 130) — litellm.afile_content appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

<details>
<summary><strong>Container-files subresource: upload and list</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (4 direct children)</summary>

- <code>upload_container_file</code> (section Cell 132) — litellm.upload_container_file appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>aupload_container_file</code> (section Cell 132) — litellm.aupload_container_file appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>list_container_files</code> (section Cell 132) — litellm.list_container_files appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.
- <code>alist_container_files</code> (section Cell 132) — litellm.alist_container_files appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>


</details>

<details>
<summary><strong>Endpoint guide, reference and checklist</strong> (7 direct children)</summary>

- <code>Official endpoint-family guide: 44 entries reviewed</code> (section Cell 134) — Notebook section covering Official endpoint-family guide: 44 entries reviewed. Follow the linked notebook for worked examples and exact evidence.
- <code>Guarded next-step patterns for the unexecuted families</code> (section Cell 136) — The reference cards not exercised here depend on actual provider clients, secure identities, gateway resources or newly released surfaces. The code resolves available symbols and displays signatures only. It does not submit a request, open a socket,…
- <code>SDK public interface inventory</code> (section 16) — LiteLLM does not expose __all__ in this release; examine public package-origin symbols, plus explicitly exposed endpoint/Router functionality. Use the installed API, not guessed names. Unrelated imported standard-library names are excluded; configuration…
- <code>Router method reference</code> (section 17) — This catalog lists all readable non-underscore Router entries and method signatures. Provider-specific classes and internal implementation details are outside the selected package and Router inventory scope. Interface inspection is not equivalent to…
<details>
<summary><strong>Search exact signatures and coverage classifications</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>registry</code> (section Cell 142) — litellm.Router.registry appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>

- <code>Gateway and production checklist (conceptual, not run)</code> (section 18) — **Adapter injection results:** file/batch operations required a narrowly scoped test-only transport factory override for this pinned version; vector store and image edits use direct HTTPHandler injection, image variation uses caller-provided sessions.…
<details>
<summary><strong>Capstone: evaluate an application against mock outputs</strong> (1 direct children)</summary>

<details>
<summary><strong>API symbols in examples</strong> (1 direct children)</summary>

- <code>completion</code> (section 19) — litellm.completion appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.

</details>


</details>


</details>

