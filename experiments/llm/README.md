
# EngiRAG — Local LLM Feasibility Experiments

## Overview

- **Sprint:** Sprint 1
- **Task:** S1-13 — Qwen3-4B / Ollama Feasibility
- **Module:** M5 — Answering Module
- **Owner:** Student 4
- **Peer Reviewer:** Student 3

This experiment evaluates the feasibility of running Qwen3-4B locally through Ollama for English and Arabic engineering question answering using controlled synthetic evidence.

The experiments assess basic grounded generation, numerical accuracy, unit preservation, insufficient evidence handling, conflicting evidence handling, and resource consumption.

## Prerequisites

- Python 3.12
- Ollama installed and running
- Qwen3-4B model
- Active project Python virtual environment
- Experiment dependencies listed in `requirements-experiments.txt`

The experiments were conducted on Windows 11 with 32 GB RAM using CPU-based inference.

## Setup

Run the following commands from the EngiRAG repository root.

Verify Ollama:

```powershell
ollama --version
```

Download the model:

```powershell
ollama pull qwen3:4b
```

Verify the installed model:

```powershell
ollama list
ollama show qwen3:4b
```

Install the experiment dependencies:

```powershell
python -m pip install -r experiments/llm/requirements-experiments.txt
```

Verify Python syntax:

```powershell
python -m py_compile experiments/llm/run_llm_feasibility.py experiments/llm/resource_monitor.py
```

## Model Configuration

The tested model configuration is documented in `model_config.json`.

| Parameter | Value |
|---|---|
| Model | qwen3:4b |
| Recorded model ID | 359d7dd4bcda |
| Quantization | Q4_K_M |
| Ollama version | 0.40.19 |
| Context size | 4096 |
| Maximum generated tokens | 2048 |
| Temperature | 0 |
| Thinking | Enabled |
| Streaming | Disabled |
| Keep alive | 10 minutes |
| Execution device | CPU |

The configuration file is a documentation record. The experiment script currently defines its configuration internally.

## Test Cases

| Test ID | Description |
|---|---|
| LLM-01 | Grounded English generation |
| LLM-02 | Cross-language Arabic generation |
| LLM-03 | Numerical values and units |
| LLM-04 | Insufficient evidence handling |
| LLM-05 | Conflicting evidence handling |

## Running the Experiments

Run an individual test:

```powershell
python experiments/llm/run_llm_feasibility.py --test LLM-01
```

Run the Arabic test:

```powershell
python experiments/llm/run_llm_feasibility.py --test LLM-02
```

Run selected tests:

```powershell
python experiments/llm/run_llm_feasibility.py --test LLM-03 LLM-04 LLM-05
```

Run all five tests sequentially:

```powershell
python experiments/llm/run_llm_feasibility.py --test all
```

## Cold-Start Measurements

To measure model loading and generation from an unloaded model, stop the model before running an individual test:

```powershell
ollama stop qwen3:4b
ollama ps
```

Confirm that the model is no longer listed, then execute the selected test.

Running all tests sequentially may reuse the loaded model. Therefore, sequential runs should not be treated as independent cold-start measurements.

## Experiment Outputs

Each experiment saves a timestamped JSON result in the `results/` directory.

Current experiment outputs include:

- Test identifier and prompt.
- Expected answer and behavior.
- Actual generated answer.
- Model configuration.
- Completion status and execution errors.
- Model loading and generation durations.
- Token counts and generation speed.
- Total wall-clock response time.
- Resource monitoring observations, where available.

Historical results are retained, including incomplete generation attempts and results collected before the resource monitor was corrected.

## Resource Monitoring

The resource monitor uses `psutil` to record:

- System RAM usage.
- System CPU utilization.
- Combined process RSS for matching Ollama and llama-server processes.
- Resource samples and observed peak values.
- Actual mean sampling interval.

The configured wait interval is one second. Actual sampling intervals may be longer due to measurement overhead.

Observed peaks are sampled measurements, not guaranteed absolute peaks. Combined process RSS may include shared memory.

## Preliminary Findings

The tested configuration successfully generated English and Arabic answers using synthetic engineering evidence.

The latest monitored representative runs recorded:

| Metric | English | Arabic |
|---|---:|---:|
| Wall-clock response time | 26.708 s | 96.037 s |
| Peak observed system RAM | 17.495 GiB | 17.486 GiB |
| Generation speed | 14.61 tokens/s | 13.70 tokens/s |

**Preliminary decision: Feasible with Limitations.**

Known limitations include high latency in the tested Arabic scenario, excessive reasoning tokens, and inconsistent preservation of exact unit notation.

Operation on the project's 16 GB hardware baseline has not yet been verified.

These experiments do not establish production readiness or full RAG system performance.

## Project Documentation

The detailed feasibility report, runtime summary, acceptance criteria, and Student 1 handover are documented in:

[ S1-13 LLM Feasibility Report ](../../docs/sprints/sprint-01/student-04/S1-13_llm_feasibility_report.md)

## Review Status

- Experimental execution: Completed.
- Independent peer review: Pending.
- Final model approval: Pending.
- Full RAG integration: Not implemented in this task.
