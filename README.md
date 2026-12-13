# DeterministicChaos: Reproducible Async Concurrency Fuzzer

[![CI](https://github.com/subratsahu3/deterministic-chaos/actions/workflows/ci.yml/badge.svg)](https://github.com/subratsahu3/deterministic-chaos/actions/workflows/ci.yml)

**Live Interactive Web App:** [https://subratsahu3.github.io/deterministic-chaos/](https://subratsahu3.github.io/deterministic-chaos/)


A deterministic failure-injection and task-interleaving harness for Python `asyncio` applications, enabling 100% reproducible race condition debugging.

## Features
- **Bit-Exact Seed Replay:** Same PRNG seed produces the identical microsecond interleaving sequence.
- **Trace Signatures:** Inspect full event timeline order to detect race sequences.
- **Zero Heavy Mocking:** Drop-in async jitter hook for coroutines.

## Run Tests
```bash
python -m unittest discover -s tests -p "test_*.py"
```

## Author
Subrat Sahu (@subratsahu3) — subratsahu195@gmail.com
