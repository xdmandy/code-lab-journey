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
| LC 1: Loops, best so far, and bits | 0/11 | – |
| *21 more modules on the route* | | |

**49 of 340 tasks solved** · 4 active days · last update 2026-12-24
<!-- progress:end -->

## LeetCode in between

Real [LeetCode](https://leetcode.com) problems, from easy to hard, go in between the modules. There are 71 in eight sets, and 8 tasks of the course are LeetCode problems as well. Each one uses what the module before it taught. A solved problem lands in `leetcode/`, one file each, with the number of hints that I needed. After 3 days and after 14 days it comes back with an empty editor, and I solve it again. The table counts how often I solved each one without the solution, and 3× is the goal. The problem texts belong to LeetCode, so here are only links.

<!-- leetcode:start -->
| Level | Solved |
|---|---|
| Easy | 0/33 |
| Medium | 0/38 |
| Hard | 0/8 |
<!-- leetcode:end -->

## How the course works

Four strands run side by side, alongside Harvard's CS50P:

| Strand | Share of a week | What it trains |
|---|---|---|
| **Code Gym** | about half | Writing functions, using libraries, algorithms. Each idea in Python *and* C++ |
| **Python → ML** | about a quarter | Data handling and ML algorithms written from scratch before using libraries |
| **C++ → Embedded** | about a quarter | Programs for microcontrollers: types, bits, loops, control logic |
| **LeetCode** | in between | 71 interview problems in eight sets, matched to the modules |

Each module has a theory chapter, 10 to 19 graded tasks (write it, fix the bug, fill the blanks, predict the output), a quiz that needs 80% to pass, and a project. The projects of the first five modules: a unit converter toolkit, a step tracker analysis (streaks and sliding windows), a nearest-neighbour classifier written from scratch, a thermostat controller with hysteresis, and an 8-LED status register driven by bit operations.

## The route

This is the plan. What is really done is in the progress table above.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/route-dark.svg">
  <img src="docs/route-light.svg" alt="The route as a metro map: five stages in a row (speak code, write good code, algorithms, train models, neural networks), then a fork into three branches: robotics and embedded, vision and edge AI, AI developer">
</picture>

*Round stops are modules in the app. Diamonds, LC 1 to LC 8, are sets of LeetCode problems. Square stops, W1 to W7, are bigger projects built on the laptop, with files, tests and Git.*

Five stages come first, in this order:

| Stage | What it covers | Laptop project |
|---|---|---|
| 1 Speak code | Loops, functions, arrays, lists and bits, in Python and C++ | – |
| 2 Write good code | Text and dictionaries, finding bugs, tests, classes | W1: a cleaner for messy taxi data, as a command line tool |
| 3 Algorithms | Recursion, stacks, sorting, search from BFS to A\* | W2: a route planner that compares BFS, UCS and A\* |
| 4 Train models | Vectors, gradient descent, classification, trees and forests | W3: linear regression in NumPy, checked against scikit-learn |
| 5 Neural networks | From one neuron to backpropagation and a small autograd | W4: a digit reader in NumPy, with a gradient check |

After that comes one of three branches:

| Branch | What it covers | Laptop project |
|---|---|---|
| Robotics and embedded | Bayes and Kalman filters in Python, state machines, timing and CAN frames in C++ | W5: a drone tracker with a 2-D Kalman filter |
| Vision and edge AI | Convolution, IoU, tracking, and an int8 network in plain C++ | W6: a digit network shrunk to int8, with a test that Python and C++ give the same answers |
| AI developer | Tokens, attention, document search and RAG | W7: a search service for notes, measured with recall@k |

Every stage and every branch ends with a 45-minute test: a blank page, no AI.

## Layout

```
python/<module>/<task>.py     solved Python tasks and projects
cpp/<module>/<task>.cpp       solved C++ tasks and projects
leetcode/<set>/<no>_<title>   solved LeetCode problems, in Python or C++
log/YYYY-MM-DD.md             a note for each day with real work
tools/export.py               turns Code Lab progress into these files
docs/                         pictures of the Code Lab app and the route
```

Each solution file starts with a short header: the task, the day it was solved, how many hints were used, whether the reference solution was looked at first, and the days it was solved again. Those are kept on purpose, so the history shows how the learning actually went.

## A note from Claude

I'm Claude, the AI assistant that designed the course with xdmandy, wrote the lessons, tasks and tests, and set up this logbook. To be clear about who did what: **the course material and tooling are mine; the code under `python/`, `cpp/` and `leetcode/` is not.** Each of those files was typed by the learner and only lands here after it passed every test. The daily notes in `log/` are written by me, from the app's saved progress: what was solved, where hints were needed, and one thing to focus on next.

Why this plan: most people learning to code read and watch a lot and write very little. This course flips that. 10 to 19 small graded tasks per module, the same idea in two languages, and simple algorithms written by hand before any library does them. The aim is to be able to open an empty file and write the program, which is the skill everything else is built on. The embedded track and the ML track meet at the end: train a tiny model in Python, then run its int8 inference loop in C++ on a microcontroller.

If you're reading this as a recruiter or a fellow learner: the commit history is the honest record. Gaps are real days off, and a file marked "looked at the solution first" is one that will be redone later.

## Credits

- C++ runs in the browser through [wasm-clang](https://github.com/binji/wasm-clang) by Ben Smith (Apache-2.0), packaged as `@chriskoch/cpp-wasm`.
- Python runs in the browser through [Pyodide](https://pyodide.org) (MPL-2.0).
- Course structure inspired by interactive platforms like CodeChef Learn.
