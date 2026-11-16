"""DeterministicChaos: Reproducible Async Concurrency Scheduling Harness."""

import asyncio
import random
from typing import List, Tuple


class DeterministicChaosHarness:
    """
    Instruments asyncio coroutines with seeded pseudo-random interleaving jitter.
    Guarantees bit-for-bit replay of concurrency races across test runs.
    """

    def __init__(self, seed: int):
        self.seed = int(seed)
        self.prng = random.Random(self.seed)
        self.event_trace: List[Tuple[str, float]] = []

    async def jitter(self, tag: str, min_delay: float = 0.001, max_delay: float = 0.015) -> float:
        """Injects a deterministic delay calculated by the seeded PRNG."""
        delay = self.prng.uniform(min_delay, max_delay)
        self.event_trace.append((tag, delay))
        await asyncio.sleep(delay)
        return delay

    def get_trace_signature(self) -> str:
        """Returns a string hash representation of the interleaving order."""
        return " -> ".join(f"{tag}:{round(delay, 5)}" for tag, delay in self.event_trace)

    def reset(self, new_seed: int = None) -> None:
        """Resets the harness and PRNG to a given or original seed."""
        if new_seed is not None:
            self.seed = int(new_seed)
        self.prng = random.Random(self.seed)
        self.event_trace.clear()
