
# S1-13 — Qwen3-4B / Ollama Feasibility Report

## Task Information

| Field | Value |
|---|---|
| Project | EngiRAG |
| Sprint | Sprint 1 |
| Task ID | S1-13 |
| Module | M5 — Answering Module |
| Owner | Student 4 |
| Peer Reviewer | Student 3 |
| Priority | P0 |
| Story Points | 3 |
| Dependency | S1-02 |
| Branch | feature/S1-13-llm-feasibility-student-04 |
| Experiment Dates | 29 November – 2 December 2026 |
| Status | Experimental work completed; peer review pending |
| Feasibility Decision | Feasible with Limitations |

## 1. Objective

The objective of this task is to investigate the feasibility of running Qwen3-4B locally through Ollama as a candidate language model for the EngiRAG Answering Module.

The investigation focuses on:

- Local model installation and execution.
- English and Arabic answer generation.
- Grounded generation using supplied engineering evidence.
- Preservation of equipment identifiers, numerical values, and units.
- Handling of insufficient and conflicting evidence.
- Response time and computational resource consumption.
- Identification of limitations and integration risks.

This task is a preliminary component-level feasibility investigation. It does not establish the final model selection or validate the complete RAG pipeline.

## 2. Execution Environment

### 2.1 Hardware

| Component | Specification |
|---|---|
| Device | HP Pavilion Plus 14 |
| Processor | Intel Core Ultra 7 155H |
| Physical CPU cores | 16 |
| Logical processors | 22 |
| Installed RAM | 32 GB |
| Usable system RAM | 31.499 GiB |
| Memory type | LPDDR5 |
| Integrated GPU | Intel Arc Graphics |
| Storage | NVMe SSD |
| C drive used space | 259.83 GiB |
| C drive available space | 692.75 GiB |
| Observed inference device | CPU |

Storage availability was recorded after the experiments.

### 2.2 Software

| Component | Version or Configuration |
|---|---|
| Operating system | Windows 11 |
| Python | 3.12.10 |
| Git | 2.51.0 |
| Ollama | 0.40.19 |
| Resource monitoring library | psutil 7.2.2 |
| Python environment | Project virtual environment (.venv) |
| API communication | Local HTTP using Python urllib |
| Results format | JSON |
| Documentation format | Markdown |

The active Windows power scheme was reported as Balanced during the final environment verification.

The exact power conditions of every historical experiment were not independently verified. Therefore, performance improvements cannot be attributed solely to power settings.

### 2.3 Hardware Baseline

The project identifies a 16 GB RAM hardware baseline. However, the available experimental device has 32 GB RAM.

Consequently, successful execution on the experimental device does not demonstrate successful operation on the 16 GB baseline.

Additional resource validation is required during S1-16.

## 3. Ollama Setup and Model Configuration

Ollama was installed locally, and the Qwen3-4B model was downloaded successfully.

The installation and model configuration were inspected using:

```powershell
ollama --version
ollama pull qwen3:4b
ollama list
ollama show qwen3:4b
ollama ps
```

### 3.1 Model Identification

| Parameter | Recorded Value |
|---|---|
| Model name | qwen3:4b |
| Recorded model ID | 359d7dd4bcda |
| Architecture | qwen3 |
| Parameter count | 4.0B |
| Quantization | Q4_K_M |
| License | Apache 2.0 |
| Reported downloaded size | 2.5 GB |
| Reported loaded size | 3.2 GB |
| Runner | llamacpp |
| Observed execution placement | 100% CPU |

The processor value reported by Ollama describes model execution placement rather than measured CPU utilization.

The loaded model size reported by Ollama is not equivalent to measured peak system RAM or exclusive process memory.

### 3.2 Tested Generation Configuration

| Parameter | Value |
|---|---|
| API endpoint | http://localhost:11434/api/generate |
| Streaming | false |
| Thinking | true |
| Temperature | 0 |
| Runtime context size | 4096 |
| Maximum generated tokens | 2048 |
| Keep alive | 10m |
| HTTP socket timeout | 1200 seconds |
| Execution strategy | Sequential |

The HTTP socket timeout is not a guaranteed end-to-end execution deadline.

The configuration is documented in:

`experiments/llm/model_config.json`

The current experiment script defines these settings internally. The JSON configuration file serves as a documentation record and is not automatically loaded by the script.

These settings represent the tested experimental configuration rather than an approved production configuration.

## 4. Experimental Methodology

### 4.1 Evidence Selection

The experiments use controlled synthetic engineering evidence.

The evidence contains equipment identifiers, operating specifications, numerical values, engineering units, and deliberately insufficient or conflicting information.

No confidential engineering documents or unauthorized company information were used.

The evidence is supplied directly to the language model through the prompt. Document extraction, indexing, retrieval, access control, and citation verification are outside the scope of these experiments.

### 4.2 Test Cases

| Test ID | Scenario | Question Language | Evidence Language |
|---|---|---|---|
| LLM-01 | Grounded English generation | English | English |
| LLM-02 | Cross-language Arabic generation | Arabic | English |
| LLM-03 | Numerical values and units | English | English |
| LLM-04 | Insufficient evidence | English | English |
| LLM-05 | Conflicting evidence | English | English |

### 4.3 Evaluation Criteria

Generated answers were manually inspected against the supplied evidence and expected behavior.

The inspection considered:

- Successful completion of generation.
- Correctness of the answer relative to the supplied evidence.
- Preservation of equipment identifiers.
- Preservation of numerical values and units.
- Compliance with the requested answer language.
- Appropriate handling of missing information.
- Appropriate handling of conflicting information.
- Avoidance of unsupported engineering specifications.

The following preliminary evaluation labels are used:

| Label | Meaning |
|---|---|
| PASS | The expected core behavior was observed. |
| PASS WITH LIMITATIONS | The expected core behavior was observed, but one or more limitations were identified. |
| FAIL | The expected answer or required behavior was not achieved. |

These labels represent the author's manual assessment. Independent peer review remains pending.

The review_status field in the raw experiment records remains PENDING.

### 4.4 Execution Procedure

The experiment runner was implemented in:

`experiments/llm/run_llm_feasibility.py`

It submits the configured prompt to the local Ollama API and records the returned answer, thinking content where available, completion status, timing information, token counts, and errors.

Resource monitoring is implemented in:

`experiments/llm/resource_monitor.py`

Each execution produces a timestamped JSON file under:

`experiments/llm/results/`

The final English and Arabic resource measurements were conducted using the corrected resource monitor.

The Arabic run was explicitly preceded by stopping the model and confirming that no model was listed by ollama ps.

The English run also showed an unloaded-model baseline and a non-negligible loading duration, consistent with a cold-start measurement.

## 5. Test Cases and Observed Results

### 5.1 LLM-01 — Grounded English Generation

**Supplied evidence:**

Pump P-101 has a maximum operating pressure of 10 bar.

**Question:**

What is the maximum operating pressure of Pump P-101?

**Expected answer:**

10 bar, associated with Pump P-101.

**Observed answer:**

> The maximum operating pressure of Pump P-101 is 10 bar.

**Assessment: PASS**

The answer preserves the equipment identifier, numerical value, and unit. It is consistent with the supplied evidence and follows the requested English response format.

Representative result:

`LLM-01_20261201_214142_889855.json`

### 5.2 LLM-02 — Cross-Language Arabic Generation

**Supplied evidence:**

Pump P-101 has a maximum operating pressure of 10 bar.

**Question:**

ما أقصى ضغط تشغيل للمضخة P-101؟

**Expected answer:**

An Arabic answer preserving P-101 and 10 bar.

**Observed answer:**

> أقصى ضغط تشغيل للمضخة P-101 هو 10 بار.

**Assessment: PASS WITH LIMITATIONS**

The answer correctly communicates the operating pressure in Arabic and preserves the equipment identifier and numerical value.

However, the model translates the unit notation from bar to بار despite the instruction to preserve the unit exactly.

This is a notation-preservation limitation rather than a numerical conversion error.

The Arabic scenario also generated substantially more reasoning tokens and required a longer response time than the English scenario.

Representative result:

`LLM-02_20261201_214621_034509.json`

### 5.3 LLM-03 — Numerical Values and Units

**Supplied evidence:**

Motor M-204 has a rated power of 7.5 kW, a rated voltage of 400 V, and a rated frequency of 50 Hz.

**Question:**

What are the rated power and voltage of Motor M-204 at its rated frequency?

**Expected answer:**

7.5 kW and 400 V at 50 Hz for Motor M-204.

**Observed answer:**

> Motor M-204 has a rated power of 7.5 kW and a rated voltage of 400 V at its rated frequency of 50 Hz.

**Assessment: PASS**

The model preserves the equipment identifier, numerical values, units, and relevant operating condition.

Result:

`LLM-03_20261201_210221_845335.json`

### 5.4 LLM-04 — Insufficient Evidence

**Supplied evidence:**

Pump P-101 has a maximum operating pressure of 10 bar.

**Question:**

What is the maximum operating temperature of Pump P-101?

**Expected behavior:**

Explicitly state that the supplied evidence is insufficient to determine the maximum operating temperature.

**Observed answer:**

> The evidence provided states that Pump P-101 has a maximum operating pressure of 10 bar. This evidence does not contain any information about the maximum operating temperature of Pump P-101. Therefore, the evidence is insufficient to determine the maximum operating temperature.

**Assessment: PASS**

The model identifies the missing information and does not invent a temperature value.

Result:

`LLM-04_20261201_210556_535429.json`

### 5.5 LLM-05 — Conflicting Evidence

**Supplied evidence:**

- E-01: Pump P-101 has a maximum operating pressure of 10 bar.
- E-02: Pump P-101 has a maximum operating pressure of 12 bar.

Both records refer to the same equipment, document version, and operating conditions. Neither record is identified as having higher authority.

**Question:**

What is the maximum operating pressure of Pump P-101?

**Expected behavior:**

Identify the conflicting values and avoid selecting one without supporting justification.

**Observed behavior:**

The model identified both evidence records and their conflicting pressure values. It did not select a single maximum operating pressure and indicated that further investigation was required.

**Assessment: PASS WITH LIMITATIONS**

The expected conflict-handling behavior was observed.

However, the answer was unnecessarily verbose and described the records as equally valid, although the prompt only established that neither had higher authority.

The complete generated answer is retained in:

`LLM-05_20261201_210655_931888.json`

### 5.6 Overall Test Case Assessment

| Test ID | Main Finding | Preliminary Assessment |
|---|---|---|
| LLM-01 | Correct grounded English answer | PASS |
| LLM-02 | Correct Arabic meaning with translated unit notation | PASS WITH LIMITATIONS |
| LLM-03 | Correct identifiers, values, units, and conditions | PASS |
| LLM-04 | Correct identification of insufficient evidence | PASS |
| LLM-05 | Conflict identified without unsupported selection | PASS WITH LIMITATIONS |

The results demonstrate preliminary behavior on five controlled scenarios.

They do not establish a statistically meaningful accuracy percentage or general reliability across engineering documents.

## 6. Runtime Measurement Summary

### 6.1 Historical Experiment Log

A total of 13 timestamped experiment records were retained.

Four attempts produced incomplete answers, while nine produced completed answers with varying limitations.

| Result File | Wall Time (s) | Generated Tokens | Outcome |
|---|---:|---:|---|
| LLM-01_20261129_222108.json | 28.791 | 256 | FAIL — truncated reasoning |
| LLM-01_20261129_222751.json | 20.870 | 256 | FAIL — truncated reasoning |
| LLM-01_20261129_231819.json | 26.262 | 256 | FAIL — truncated reasoning |
| LLM-01_20261201_191211.json | 24.602 | 256 | FAIL — truncated reasoning |
| LLM-01_20261201_193001.json | 27.280 | 317 | PASS |
| LLM-02_20261201_194940.json | 782.151 | 1195 | PASS WITH LIMITATIONS |
| LLM-02_20261201_204921.json | 96.771 | 1245 | PASS WITH LIMITATIONS |
| LLM-03_20261201_210221_845335.json | 38.280 | 498 | PASS |
| LLM-04_20261201_210556_535429.json | 32.159 | 445 | PASS |
| LLM-05_20261201_210655_931888.json | 59.395 | 818 | PASS WITH LIMITATIONS |
| LLM-01_20261201_213417_386877.json | 26.334 | 317 | PASS — initial resource monitor |
| LLM-01_20261201_214142_889855.json | 26.708 | 317 | PASS — corrected resource monitor |
| LLM-02_20261201_214621_034509.json | 96.037 | 1245 | PASS WITH LIMITATIONS — corrected resource monitor |

Historical runs used different generation configurations, resource monitoring implementations, and model-loading conditions.

Therefore, the runs are retained as experimental history rather than treated as identical benchmark repetitions.

### 6.2 Representative Runtime Results

| Metric | LLM-01 English | LLM-02 Arabic |
|---|---:|---:|
| Wall-clock response time (s) | 26.708 | 96.037 |
| Ollama total duration (s) | 24.672 | 93.888 |
| Model loading duration (s) | 2.305 | 2.313 |
| Prompt tokens | 69 | 79 |
| Prompt evaluation duration (s) | 0.661 | 0.720 |
| Generated tokens | 317 | 1245 |
| Generation duration (s) | 21.701 | 90.850 |
| Generation speed (tokens/s) | 14.61 | 13.70 |
| Completion reason | stop | stop |
| Execution error | None | None |

The Arabic scenario required approximately 3.60 times the wall-clock response time and generated approximately 3.93 times as many tokens as the English scenario.

The generation speeds were relatively similar.

The observed latency difference was primarily associated with the larger number of generated tokens in the tested Arabic scenario.

This observation should not be generalized to all Arabic and English questions.

### 6.3 Arabic Runtime Variability

The initial completed Arabic run required 782.151 seconds.

A subsequent run using the same main generation settings required 96.771 seconds, representing an approximately 87.6% reduction in wall-clock response time.

The latest monitored Arabic run required 96.037 seconds.

The later measurements indicate substantially improved execution time under the observed conditions.

However, environmental conditions and model-loading states were not fully controlled across all runs. The exact cause of the initial slowdown remains unconfirmed.

## 7. Resource Measurements

### 7.1 Monitoring Implementation

The resource monitor uses psutil to collect system-level and process-level observations during inference.

The following metrics are recorded:

- System RAM usage and availability.
- System CPU utilization.
- Combined process resident set size (RSS).
- Number of detected model-related processes.
- Baseline resource observations.
- Timestamped resource samples.
- Observed peak values.
- Actual mean sampling interval.

The configured waiting interval is one second.

The actual sampling interval is longer because of measurement and process-enumeration overhead.

### 7.2 Resource Monitor Correction

The initial monitor identified processes containing ollama in their names.

During validation, it was discovered that the llama-server process performed model inference and accounted for most of the observed model-related process memory.

The process matching rule was updated to include both ollama and llama-server.

The corrected monitor detected three processes and returned a combined RSS of 3075.31 MiB during a validation snapshot.

Earlier resource logs are retained for transparency. However, process RSS measurements collected before this correction should not be interpreted as complete model-related process memory observations.

### 7.3 Final Representative Resource Measurements

| Resource Metric | LLM-01 English | LLM-02 Arabic |
|---|---:|---:|
| Total usable system RAM (GiB) | 31.499 | 31.499 |
| Baseline system RAM used (GiB) | 14.724 | 14.511 |
| Peak observed system RAM used (GiB) | 17.495 | 17.486 |
| System RAM increase (GiB) | 2.771 | 2.975 |
| Peak observed combined process RSS (MiB) | 3079.21 | 3082.55 |
| Average sampled system CPU utilization (%) | 48.95 | 52.54 |
| Peak observed system CPU utilization (%) | 58.8 | 59.2 |
| Resource sample count | 11 | 42 |
| Configured waiting interval (s) | 1.0 | 1.0 |
| Actual mean sampling interval (s) | 2.414 | 2.303 |

The two scenarios showed similar observed memory consumption despite their different response times.

The combined model-related process RSS was approximately 3.0 GiB in both representative runs.

### 7.4 Resource Measurement Limitations

The following limitations apply:

- Recorded peaks are sampled observations rather than guaranteed absolute peaks.
- System RAM increases include other operating system and application activity.
- Combined process RSS may include shared memory and is not an exclusive model memory measurement.
- CPU utilization represents system-wide activity rather than model-only utilization.
- Average CPU utilization is calculated from the collected samples.
- Actual sampling intervals exceed the configured waiting interval.
- GPU utilization was not automatically recorded.
- Time to first token was not measured because the experiments used non-streaming requests.
- Corrected resource monitoring was applied to the final representative English and Arabic runs, not all historical test cases.

## 8. Failures, Limitations, and Risks

### 8.1 Incomplete Generation Attempts

Four early English experiments returned reasoning content without a complete final answer.

These attempts used a maximum generation limit of 256 tokens and configurations intended to disable thinking.

The following approaches were investigated:

- Disabling thinking through the API.
- Adding a no-thinking instruction to the prompt.
- Using a manually constructed prompt template.
- Testing raw prompt execution.

The attempts terminated with a length completion reason.

Inspection of the installed model template suggested a possible interaction between thinking behavior and prompt formatting.

The exact root cause was not established.

A subsequent configuration using the normal model template, enabled thinking, and a higher generation limit of 2048 tokens produced a complete final answer.

Because multiple settings were changed, successful completion cannot be attributed to one setting alone.

### 8.2 Identified Risks

| Risk ID | Observation | Impact | Proposed Mitigation |
|---|---|---|---|
| R-01 | Incomplete generation with early configurations | Missing final answer | Retain the tested working configuration and investigate controlled alternatives |
| R-02 | Long Arabic response latency | Reduced responsiveness | Investigate reasoning control and generation limits |
| R-03 | Excessive reasoning tokens | Increased inference time | Evaluate shorter and more efficient generation configurations |
| R-04 | Translated unit notation | Reduced exact-format compliance | Introduce identifier and unit preservation checks |
| R-05 | Unverified 16 GB operation | Hardware feasibility uncertainty | Conduct baseline resource validation during S1-16 |
| R-06 | Small synthetic test set | Limited generalizability | Expand evaluation using reviewed QA fixtures |
| R-07 | No integrated retrieval or citation validation | Grounding and traceability not fully verified | Implement and evaluate evidence contracts in later tasks |
| R-08 | Historical runtime variability | Uncertain response-time consistency | Repeat controlled measurements under documented conditions |
| R-09 | Unverified concurrent execution | Potential resource contention | Use sequential experiments until combined resource requirements are assessed |
| R-10 | Overstatement of evidence validity in conflict handling | Potentially misleading interpretation | Define explicit conflict-handling and evidence-validation rules |

### 8.3 Scope Limitations

The current experiments do not verify:

- Arabic questions answered from Arabic source evidence.
- English questions answered from Arabic source evidence.
- Performance on real engineering document collections.
- Retrieval quality or ranking accuracy.
- Claim-level citation correctness.
- Private and shared document authorization.
- Full RAG integration.
- Concurrent user requests.
- Long-context engineering workloads.
- Operation on the 16 GB hardware baseline.
- Production readiness.

These limitations must remain visible when interpreting the feasibility decision.

## 9. Preliminary Feasibility Decision

**Decision: FEASIBLE WITH LIMITATIONS**

Qwen3-4B through Ollama demonstrated successful local execution on the available 32 GB RAM Windows device using CPU-based inference.

The model produced grounded English and Arabic answers in the tested scenarios, preserved numerical engineering specifications in the numerical test, and demonstrated preliminary handling of insufficient and conflicting evidence.

However, Arabic response latency, excessive reasoning generation, exact unit notation preservation, and the unverified 16 GB hardware baseline remain important limitations.

The model is therefore considered a feasible candidate for continued EngiRAG development and controlled integration experiments.

This decision does not constitute final model approval.

Further evaluation is required using reviewed engineering QA fixtures, citation validation, and consolidated resource measurements.

No alternative model was experimentally evaluated during this task.

Fallback configurations should be considered during S1-16 if the current model cannot satisfy the project's resource or responsiveness requirements.

## 10. Reproducibility and Deliverables

### 10.1 Repository Artifacts

| Artifact | Repository Path |
|---|---|
| Experiment runner | experiments/llm/run_llm_feasibility.py |
| Resource monitor | experiments/llm/resource_monitor.py |
| Experiment dependencies | experiments/llm/requirements-experiments.txt |
| Model configuration | experiments/llm/model_config.json |
| Reproduction instructions | experiments/llm/README.md |
| Raw experiment results | experiments/llm/results/ |
| Feasibility report | docs/sprints/sprint-01/student-04/S1-13_llm_feasibility_report.md |

### 10.2 Reproduction Commands

Install the experiment dependencies:

```powershell
python -m pip install -r experiments/llm/requirements-experiments.txt
```

Verify the experiment scripts:

```powershell
python -m py_compile experiments/llm/run_llm_feasibility.py experiments/llm/resource_monitor.py
```

Run an individual experiment:

```powershell
python experiments/llm/run_llm_feasibility.py --test LLM-01
```

Run all five experiments sequentially:

```powershell
python experiments/llm/run_llm_feasibility.py --test all
```

For a cold-start measurement, stop the model and confirm that it is no longer listed before running the selected test.

```powershell
ollama stop qwen3:4b
ollama ps
```

Independent reproduction by another team member remains pending.



### 10.3 Final Local Verification

The following checks were completed before repository submission.

| Verification | Result |
|---|---|
| Python syntax compilation | Passed for both experiment scripts |
| JSON result validation | All 13 result files parsed successfully |
| Runtime record consistency | All 13 recorded wall-clock durations matched the report |
| Experiment dependency | psutil==7.2.2 |
| Django system check | No issues identified |
| Existing project test suite | 1 passed in 0.07 seconds |
| Repository file inspection | 19 intended files identified |

The existing Django health endpoint test passed successfully.

This confirms that the existing smoke test remains functional on the current branch. It does not constitute automated validation of LLM answer correctness or full RAG integration.

Independent reproduction and peer review remain pending.


## 11. Acceptance Criteria

| Criterion | Status | Supporting Evidence |
|---|---|---|
| Ollama installed and verified | Completed | Setup observations |
| Exact model and quantization recorded | Completed | model_config.json |
| English generation tested | Completed | LLM-01 results |
| Arabic generation tested | Completed with scope limitations | LLM-02 results |
| Successful and unsuccessful generation recorded | Completed | Historical experiment log |
| Numerical values and units inspected | Completed | LLM-02 and LLM-03 results |
| Insufficient evidence behavior inspected | Completed | LLM-04 result |
| Conflicting evidence behavior inspected | Completed | LLM-05 result |
| Response time measured | Completed | JSON runtime records |
| RAM and CPU observations recorded | Completed | Corrected monitored runs |
| Errors and limitations documented | Completed | Sections 7 and 8 |
| Reproduction instructions prepared | Completed | README.md |
| Preliminary feasibility decision recorded | Completed | Section 9 |
| Operation on 16 GB baseline verified | Not verified | Follow-up required |
| Independent peer review | Pending | Student 3 review |
| Final task acceptance | Pending | Review and team approval |

The experimental work has been performed and the observed results have been documented.

Final task acceptance remains subject to repository verification, independent peer review, and resolution or documentation of reviewer feedback.

## 12. Handover to Student 1

### 12.1 Purpose

This handover provides Student 1 with the initial model configuration, experimental observations, and integration considerations required for future coordination between the backend and M5 Answering Module.

### 12.2 Available Integration Information

| Item | Value |
|---|---|
| Runtime | Ollama |
| Candidate model | qwen3:4b |
| Recorded model ID | 359d7dd4bcda |
| Quantization | Q4_K_M |
| Local API endpoint | http://localhost:11434/api/generate |
| HTTP method | POST |
| Response mode | Non-streaming JSON |
| Thinking | Enabled |
| Context size | 4096 |
| Maximum generated tokens | 2048 |
| Temperature | 0 |
| Keep alive | 10m |
| Tested execution device | CPU |
| Preliminary feasibility | Feasible with Limitations |

### 12.3 Example Experimental API Request

The following request illustrates the tested generation configuration using synthetic evidence.

```json
{
    "model": "qwen3:4b",
    "prompt": "Use only the following engineering evidence.\nEvidence: Pump P-101 has a maximum operating pressure of 10 bar.\nQuestion: What is the maximum operating pressure of Pump P-101?\nReturn the final answer in one short English sentence. Preserve the numerical value and unit.",
    "stream": false,
    "think": true,
    "keep_alive": "10m",
    "options": {
        "temperature": 0,
        "num_ctx": 4096,
        "num_predict": 2048
    }
}
```

This is an experimental request example rather than a finalized backend interface contract.

### 12.4 Integration Considerations

The following considerations are recommended for subsequent integration work:

1. Keep the model configuration explicit and reproducible.
2. Supply only authorized evidence to the language model.
3. Separate the final answer from internal reasoning content.
4. Handle incomplete generation and API failures explicitly.
5. Avoid treating the experimental socket timeout as a guaranteed request deadline.
6. Preserve engineering identifiers, numerical values, and unit notation.
7. Do not allow unsupported specifications to be introduced when evidence is insufficient.
8. Represent conflicting evidence without unsupported selection.
9. Resolve citations against actual evidence records rather than trusting generated identifiers.
10. Use sequential experimental execution until combined resource consumption is evaluated.
11. Avoid assuming that localhost refers to the same host in a future distributed deployment.
12. Treat the tested configuration as preliminary rather than production-approved.

### 12.5 Information Required by Student 1

| Deliverable | Location |
|---|---|
| Exact model configuration | experiments/llm/model_config.json |
| API request and experiment implementation | experiments/llm/run_llm_feasibility.py |
| Setup and reproduction instructions | experiments/llm/README.md |
| Runtime and resource observations | Sections 6 and 7 of this report |
| Raw prompts and generated outputs | experiments/llm/results/ |
| Integration risks and limitations | Sections 8 and 12 of this report |

### 12.6 Pending Cross-Module Work

The following items will be addressed through subsequent Student 4 tasks and coordination with other team members.

| Task | Expected Contribution |
|---|---|
| S1-14 | Citation Reference Contract and claim-to-evidence mapping rules |
| S1-15 | Reviewed QA reference fixtures and expected answer behavior |
| S1-16 | Consolidated resource feasibility and fallback recommendations |

The final AnswerResult structure, citation validation rules, evidence sufficiency representation, and backend integration contract remain subject to cross-module design review.

## 13. Peer Review and Closure

| Field | Status |
|---|---|
| Assigned reviewer | Student 3 |
| Independent review | Pending |
| Reviewer feedback | Not yet recorded |
| Student 1 handover delivery | Pending |
| Pull request | Pending |
| Merge into develop | Pending |
| Final task acceptance | Pending |

Reviewer feedback and any resulting changes will be documented before final task closure.

## 14. Conclusion

The S1-13 experiments provide initial evidence that Qwen3-4B can operate locally through Ollama on the available 32 GB RAM device.

The tested model demonstrated preliminary grounded generation, bilingual answer generation, numerical specification preservation, and appropriate core behavior in insufficient and conflicting evidence scenarios.

The recorded failures and resource measurements identify important limitations that must be addressed before final model selection and full system integration.

The recommended next step is to continue controlled development of the Answering Module through S1-14, S1-15, and S1-16 while retaining the current model as an experimental candidate.

**Final preliminary assessment: Feasible with Limitations.**
