import asyncio
import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from deterministic_chaos.core import DeterministicChaosHarness


class TestDeterministicChaosHarness(unittest.IsolatedAsyncioTestCase):
    async def test_reproducible_interleaving_trace(self):
        # Run 1 with seed 1337
        h1 = DeterministicChaosHarness(seed=1337)
        for i in range(4):
            await h1.jitter(f"task_{i}")
        sig1 = h1.get_trace_signature()

        # Run 2 with seed 1337
        h2 = DeterministicChaosHarness(seed=1337)
        for i in range(4):
            await h2.jitter(f"task_{i}")
        sig2 = h2.get_trace_signature()

        self.assertEqual(sig1, sig2)

    async def test_different_seeds_diverge(self):
        h1 = DeterministicChaosHarness(seed=101)
        h2 = DeterministicChaosHarness(seed=202)

        await h1.jitter("op")
        await h2.jitter("op")

        self.assertNotEqual(h1.event_trace[0][1], h2.event_trace[0][1])

    async def test_reset_preserves_determinism(self):
        h = DeterministicChaosHarness(seed=777)
        d1 = await h.jitter("step")
        h.reset()
        d2 = await h.jitter("step")
        self.assertEqual(d1, d2)


if __name__ == "__main__":
    unittest.main()
