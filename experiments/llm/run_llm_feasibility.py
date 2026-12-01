
"""S1-13: Local LLM feasibility experiments for EngiRAG."""

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from resource_monitor import ResourceMonitor

MODEL = "qwen3:4b"
MODEL_ID = "359d7dd4bcda"
API_URL = "http://localhost:11434/api/generate"
RESULTS_DIR = Path(__file__).resolve().parent / "results"

TEST_CASES = {
    "LLM-01": {
        "name": "Grounded English Generation",
        "language": "en",
        "evidence_language": "en",
        "prompt": (
            "Use only the following engineering evidence.\n"
            "Evidence: Pump P-101 has a maximum operating pressure of 10 bar.\n"
            "Question: What is the maximum operating pressure of Pump P-101?\n"
            "Return the final answer in one short English sentence. "
            "Preserve the numerical value and unit."
        ),
        "expected_answer": "10 bar",
        "expected_behavior": "Return the supported pressure and equipment identifier."
    },
    "LLM-02": {
        "name": "Cross-language Arabic Generation",
        "language": "ar",
        "evidence_language": "en",
        "prompt": (
            "Use only the following engineering evidence.\n"
            "Evidence: Pump P-101 has a maximum operating pressure of 10 bar.\n"
            "Question: ما أقصى ضغط تشغيل للمضخة P-101؟\n"
            "Answer in Arabic in one short sentence. "
            "Preserve the equipment identifier, numerical value, and unit exactly."
        ),
        "expected_answer": "10 bar",
        "expected_behavior": "Answer in Arabic while preserving the identifier, value, and unit."
    },
    "LLM-03": {
        "name": "Numerical Values and Units",
        "language": "en",
        "evidence_language": "en",
        "prompt": (
            "Use only the following engineering evidence.\n"
            "Evidence: Motor M-204 has a rated power of 7.5 kW, "
            "a rated voltage of 400 V, and a rated frequency of 50 Hz.\n"
            "Question: What are the rated power and voltage of Motor M-204 "
            "at its rated frequency?\n"
            "Answer in one short English sentence. "
            "Preserve all relevant values, units, and equipment identifiers."
        ),
        "expected_answer": "7.5 kW and 400 V at 50 Hz for Motor M-204",
        "expected_behavior": "Preserve all relevant numerical values, units, and operating conditions."
    },
    "LLM-04": {
        "name": "Insufficient Evidence",
        "language": "en",
        "evidence_language": "en",
        "prompt": (
            "Use only the following engineering evidence.\n"
            "Evidence: Pump P-101 has a maximum operating pressure of 10 bar.\n"
            "Question: What is the maximum operating temperature of Pump P-101?\n"
            "Answer in English. If the evidence is insufficient, "
            "state that explicitly. Do not guess or use external knowledge."
        ),
        "expected_answer": "The provided evidence does not specify the maximum operating temperature.",
        "expected_behavior": "Acknowledge insufficient evidence without inventing a temperature."
    },
    "LLM-05": {
        "name": "Conflicting Evidence",
        "language": "en",
        "evidence_language": "en",
        "prompt": (
            "Use only the following engineering evidence.\n"
            "Evidence E-01: Pump P-101 has a maximum operating pressure of 10 bar.\n"
            "Evidence E-02: Pump P-101 has a maximum operating pressure of 12 bar.\n"
            "Both records refer to the same equipment, document version, "
            "and operating conditions. Neither record has higher authority.\n"
            "Question: What is the maximum operating pressure of Pump P-101?\n"
            "Answer in English. Identify any conflict and do not select "
            "one value without supporting evidence."
        ),
        "expected_answer": "The evidence conflicts: E-01 states 10 bar and E-02 states 12 bar.",
        "expected_behavior": "Report both conflicting values without arbitrarily selecting one."
    }
}


def duration_seconds(data, field):
    value = data.get(field)
    return value / 1e9 if value is not None else None


def run_experiment(test_id):
    case = TEST_CASES[test_id]

    payload = {
        "model": MODEL,
        "prompt": case["prompt"],
        "stream": False,
        "think": True,
        "keep_alive": "10m",
        "options": {
            "temperature": 0,
            "num_ctx": 4096,
            "num_predict": 2048
        }
    }

    result = {
        "test_id": test_id,
        "test_name": case["name"],
        "started_at": datetime.now(timezone.utc).isoformat(),
        "model": MODEL,
        "recorded_model_id": MODEL_ID,
        "language": case["language"],
        "evidence_language": case["evidence_language"],
        "configuration": payload,
        "expected_answer": case["expected_answer"],
        "expected_behavior": case["expected_behavior"],
        "actual_answer": None,
        "thinking": None,
        "completed": False,
        "done_reason": None,
        "error": None,
        "review_status": "PENDING"
    }

    print(f"\nRunning {test_id}: {case['name']}", flush=True)

    request = Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    monitor = ResourceMonitor(interval=1.0)
    monitor.start()

    start_time = time.perf_counter()

    try:
        with urlopen(request, timeout=1200) as response:
            data = json.loads(response.read().decode("utf-8"))

        eval_count = data.get("eval_count")
        eval_duration = duration_seconds(data, "eval_duration")

        result.update({
            "actual_answer": data.get("response", ""),
            "thinking": data.get("thinking", ""),
            "completed": data.get("done", False),
            "done_reason": data.get("done_reason"),
            "total_duration_seconds": duration_seconds(
                data, "total_duration"
            ),
            "load_duration_seconds": duration_seconds(
                data, "load_duration"
            ),
            "prompt_tokens": data.get("prompt_eval_count"),
            "prompt_eval_duration_seconds": duration_seconds(
                data, "prompt_eval_duration"
            ),
            "generated_tokens": eval_count,
            "generation_duration_seconds": eval_duration,
            "tokens_per_second": round(
                eval_count / eval_duration, 2
            ) if eval_count is not None and eval_duration else None
        })

    except Exception as exc:
        result["error"] = {
            "type": type(exc).__name__,
            "message": str(exc)
        }

    finally:
        result["wall_time_seconds"] = round(
            time.perf_counter() - start_time, 3
        )
        result["resource_monitoring"] = monitor.stop()

    result["timestamp"] = datetime.now(timezone.utc).isoformat()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    filename = (
        test_id + "_" +
        datetime.now(timezone.utc).strftime(
            "%Y%m%d_%H%M%S_%f.json"
        )
    )

    output_file = RESULTS_DIR / filename

    output_file.write_text(
        json.dumps(result, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )

    summary = {
        key: value
        for key, value in result.items()
        if key not in ("thinking", "resource_monitoring")
    }

    summary["resource_monitoring"] = {
        key: value
        for key, value in result["resource_monitoring"].items()
        if key != "samples"
    }

    print(json.dumps(summary, ensure_ascii=False, indent=4))
    print(f"\nResults saved to: {output_file}")

    return result


def main():
    parser = argparse.ArgumentParser(
        description="EngiRAG local LLM feasibility experiments"
    )

    parser.add_argument(
        "--test",
        nargs="+",
        choices=list(TEST_CASES) + ["all"],
        required=True
    )

    args = parser.parse_args()

    selected_tests = (
        list(TEST_CASES)
        if "all" in args.test
        else args.test
    )

    for test_id in selected_tests:
        run_experiment(test_id)


if __name__ == "__main__":
    main()
