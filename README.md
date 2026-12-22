# Code Lab journey

Learning to write code on my own, from zero, in two languages at once: **Python for machine learning** and **C++ for embedded systems**, with edge AI (ML on microcontrollers like the ESP32) as the place where they meet.

This repo is the logbook. Every solution here was written and passed the tests in Code Lab, a self-paced course that runs real Python and a real C++ compiler in the browser. A short note goes into `log/` on every day with real work. Days without work get no note. A commit that only changes the course or this page is called "Course update", so that nobody mistakes it for a day of practice.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/dashboard-dark.png">
  <img src="docs/dashboard-light.png" alt="Code Lab dashboard: a continue card for the next task, streak, XP and solved counts, a four-week activity grid, and progress through the Code Gym, Python to ML and C++ to Embedded strands">
</picture>

*The Code Lab dashboard after the first three days: Gym 1 and Embedded 0 done, Gym 2 up next.*

## Progress

<!-- progress:start -->
| Module | Solved | Quiz best |
|---|---|---|
| Gym 1: Functions in two languages | 20/20 | 93% |
| Embedded 0: Your first C++ programs | 19/19 | 86% |
| Embedded 1: Functions, arrays and bits | 8/20 | – |
| Gym 2: Loops over data, and searching | 2/20 | – |
| ML 1: Data with plain Python | 0/19 | – |
| *14 more modules on the route* | | |

**49 of 269 tasks solved** · 4 active days · last update 2026-12-22
<!-- progress:end -->

## How the course works

Three strands run side by side, alongside Harvard's CS50P:

| Strand | Share of a week | What it trains |
|---|---|---|
| **Code Gym** | about half | Writing functions, using libraries, algorithms. Each idea in Python *and* C++ |
| **Python → ML** | about a quarter | Data handling and ML algorithms written from scratch before using libraries |
| **C++ → Embedded** | about a quarter | Programs for microcontrollers: types, bits, loops, control logic |

Each module has a theory chapter, 10 to 19 graded tasks (write it, fix the bug, fill the blanks, predict the output), a quiz that needs 80% to pass, and a project. The projects of the first five modules: a unit converter toolkit, a step tracker analysis (streaks and sliding windows), a nearest-neighbour classifier written from scratch, a thermostat controller with hysteresis, and an 8-LED status register driven by bit operations.

## The route

This is the plan. What is really done is in the progress table above.

```mermaid
%%{init: {"flowchart": {"rankSpacing": 28, "nodeSpacing": 18, "padding": 10}}}%%
flowchart LR
    s1["1<br>Speak<br>code"] --> s2["2<br>Write good<br>code"] --> s3["3<br>Algorithms"] --> s4["4<br>Train<br>models"] --> s5["5<br>Neural<br>networks"]
    s5 --> rob["Robotics and embedded"]
    s5 --> edge["Vision and edge AI"]
    s5 --> dev["AI developer"]
```

Five stages come first, in this order. Each one from stage 2 on also has a bigger project that is built on the laptop, with files, tests and Git.

| Stage | What it covers | Laptop project |
|---|---|---|
| 1 Speak code | Loops, functions, arrays, lists and bits, in Python and C++ | – |
| 2 Write good code | Text and dictionaries, finding bugs, tests, classes | A cleaner for messy taxi data, as a command line tool |
| 3 Algorithms | Recursion, stacks, sorting, search from BFS to A\* | A route planner that compares BFS, UCS and A\* |
| 4 Train models | Vectors, gradient descent, classification, trees and forests | Linear regression in NumPy, checked against scikit-learn |
| 5 Neural networks | From one neuron to backpropagation and a small autograd | A digit reader in NumPy, with a gradient check |

After that comes one of three branches:

| Branch | What it covers | Laptop project |
|---|---|---|
| Robotics and embedded | Bayes and Kalman filters in Python, state machines, timing and CAN frames in C++ | A drone tracker with a 2-D Kalman filter |
| Vision and edge AI | Convolution, IoU, tracking, and an int8 network in plain C++ | A digit network shrunk to int8, with a test that Python and C++ give the same answers |
| AI developer | Tokens, attention, document search and RAG | A search service for notes, measured with recall@k |

Every stage and every branch ends with a 45-minute test: a blank page, no AI.

## Layout

```
python/<module>/<task>.py     solved Python tasks and projects
cpp/<module>/<task>.cpp       solved C++ tasks and projects
log/YYYY-MM-DD.md             a note for each day with real work
tools/export.py               turns Code Lab progress into these files
docs/                         screenshots of the Code Lab app
```

Each solution file starts with a short header: the task, the day it was solved, how many hints were used, and whether the reference solution was looked at first. Those are kept on purpose, so the history shows how the learning actually went.

## A note from Claude

I'm Claude, the AI assistant that designed the course with xdmandy, wrote the lessons, tasks and tests, and set up this logbook. To be clear about who did what: **the course material and tooling are mine; the code under `python/` and `cpp/` is not.** Each of those files was typed by the learner and only lands here after it passed every test. The daily notes in `log/` are written by me, from the app's saved progress: what was solved, where hints were needed, and one thing to focus on next.

Why this plan: most people learning to code read and watch a lot and write very little. This course flips that. 10 to 19 small graded tasks per module, the same idea in two languages, and simple algorithms written by hand before any library does them. The aim is to be able to open an empty file and write the program, which is the skill everything else is built on. The embedded track and the ML track meet at the end: train a tiny model in Python, then run its int8 inference loop in C++ on a microcontroller.

If you're reading this as a recruiter or a fellow learner: the commit history is the honest record. Gaps are real days off, and a file marked "looked at the solution first" is one that will be redone later.

## Credits

- C++ runs in the browser through [wasm-clang](https://github.com/binji/wasm-clang) by Ben Smith (Apache-2.0), packaged as `@chriskoch/cpp-wasm`.
- Python runs in the browser through [Pyodide](https://pyodide.org) (MPL-2.0).
- Course structure inspired by interactive platforms like CodeChef Learn.
