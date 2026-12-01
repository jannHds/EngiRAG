
"""Resource monitoring for EngiRAG local LLM experiments."""

import threading
import time
from statistics import mean

import psutil


GIB = 1024 ** 3
MIB = 1024 ** 2


class ResourceMonitor:

    def __init__(self, interval=1.0):
        self.interval = interval
        self.samples = []
        self.baseline = None
        self.started_at = None
        self.stop_event = threading.Event()
        self.thread = None

    @staticmethod
    def get_ollama_memory():
        total_rss = 0
        process_count = 0

        for process in psutil.process_iter(["name", "memory_info"]):
            try:
                name = (process.info["name"] or "").lower()

                if "ollama" in name or "llama-server" in name:
                    memory_info = process.info["memory_info"]

                    if memory_info is not None:
                        total_rss += memory_info.rss
                        process_count += 1

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        return (
            round(total_rss / MIB, 2)
            if process_count else None,
            process_count
        )

    def collect_sample(self):
        memory = psutil.virtual_memory()
        ollama_rss, process_count = self.get_ollama_memory()

        return {
            "elapsed_seconds": round(
                time.perf_counter() - self.started_at, 3
            ),
            "system_ram_used_gib": round(
                (memory.total - memory.available) / GIB, 3
            ),
            "system_ram_available_gib": round(
                memory.available / GIB, 3
            ),
            "system_ram_percent": memory.percent,
            "system_cpu_percent": psutil.cpu_percent(interval=None),
            "ollama_process_rss_mib": ollama_rss,
            "ollama_process_count": process_count
        }

    def monitor(self):
        psutil.cpu_percent(interval=None)

        while not self.stop_event.wait(self.interval):
            self.samples.append(self.collect_sample())

    def start(self):
        self.samples = []
        self.stop_event.clear()
        self.started_at = time.perf_counter()

        psutil.cpu_percent(interval=None)
        self.baseline = self.collect_sample()

        self.thread = threading.Thread(
            target=self.monitor,
            daemon=True
        )

        self.thread.start()

    def stop(self):
        self.stop_event.set()

        if self.thread is not None:
            self.thread.join()

        if not self.samples:
            return {
                "sampling_interval_seconds": self.interval,
                "sample_count": 0,
                "baseline": self.baseline,
                "summary": None,
                "samples": []
            }

        ram_values = [
            sample["system_ram_used_gib"]
            for sample in self.samples
        ]

        cpu_values = [
            sample["system_cpu_percent"]
            for sample in self.samples
        ]

        ollama_values = [
            sample["ollama_process_rss_mib"]
            for sample in self.samples
            if sample["ollama_process_rss_mib"] is not None
        ]

        peak_ram = max(ram_values)


        sample_intervals = [
            current["elapsed_seconds"] - previous["elapsed_seconds"]
            for previous, current in zip(
                self.samples, self.samples[1:]
            )
        ]

        return {
            "sampling_interval_seconds": self.interval,
            "sample_count": len(self.samples),
            "actual_mean_sampling_interval_seconds": (
                round(mean(sample_intervals), 3)
                if sample_intervals else None
            ),
            "baseline": self.baseline,
            "summary": {
                "total_system_ram_gib": round(
                    psutil.virtual_memory().total / GIB, 3
                ),
                "baseline_system_ram_used_gib":
                    self.baseline["system_ram_used_gib"],
                "peak_observed_system_ram_used_gib":
                    peak_ram,
                "system_ram_increase_gib": round(
                    peak_ram -
                    self.baseline["system_ram_used_gib"], 3
                ),
                "average_system_cpu_percent": round(
                    mean(cpu_values), 2
                ),
                "peak_observed_system_cpu_percent":
                    max(cpu_values),
                "peak_observed_ollama_rss_mib":
                    max(ollama_values) if ollama_values else None
            },
            "samples": self.samples
        }
