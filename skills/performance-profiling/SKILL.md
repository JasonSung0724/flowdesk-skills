---
name: performance-profiling
description: "Find and fix what makes something slow or heavy, by measuring. Use for slow pages, endpoints, queries, jobs, builds or high memory or CPU."
---

# Performance profiling

Measure first. Intuition about where time goes is usually wrong.

## 1. Define the problem
What is slow, for whom, under what conditions, and how fast must it be? Get a number and a target ("p95 of the search endpoint is 2.4 s; target under 500 ms").

## 2. Reproduce and measure
- Build a repeatable case with realistic data size. Small test data hides everything.
- Measure several runs; note the spread. Warm and cold are different measurements.
- Use the right tool: a profiler for CPU and memory, the query plan for databases, tracing for requests across services, the browser's performance panel for pages.

## 3. Find the bottleneck
Look at where the time actually is, top-down. The usual suspects:
- **Too much work**: queries in a loop, loading everything to use a little, repeated computation, quadratic algorithms on growing data.
- **Waiting**: sequential calls that could run together, missing indexes, lock contention, chatty network calls.
- **Memory**: unbounded caches or lists, large copies, leaks through listeners and closures.
- **Frontend**: large bundles, render blocking, layout thrashing, unnecessary re-renders, unoptimized images.

## 4. Fix one thing
Change the biggest contributor only, then measure again. Keep the change if the number improved; revert if not. Order of preference: do less work, do it once (cache with a clear invalidation rule), do it in bulk, do it in parallel, do it later.

## 5. Guard it
Record before and after. Add a check where a regression would be costly (a query count assertion, a budget, a benchmark).

## Don't
- Don't optimize what the measurement doesn't blame.
- Don't trade away correctness or clarity for a gain nobody will notice.
- Don't report an improvement without the numbers.
