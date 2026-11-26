![AnalogueGravity-Lab cover](assets/cover.png)

# AnalogueGravity-Lab 🌊🕳️

**Analogue Gravity Lab — Acoustic Horizons, Surface Gravity, and the Hawking Temperature of a Flowing River** — by Darion Kellar

AnalogueGravity-Lab is an **educational analogue gravity lab** in ONE pure-Python file. A fluid streaming toward +x accelerates through its own sound speed — v(x) = 0.9 + 0.5·tanh((x − 0.3)/1.7) rising while c(x) = 1.1 − 0.3·tanh((x − 0.3)/1.7) falls — and where the two cross, sound downstream can never propagate back upstream: an **acoustic horizon** (Unruh's dumb hole). The lab locates that horizon **numerically** (bisection on g(x) = c − |v|) and checks it against the **analytic crossing** x_h = a + w·atanh(s*) — they land on the same number, **0.734202**, with v(x_h) = c(x_h) = **1.025** exactly. 🌊

From the horizon it computes the **surface gravity** κ — the gradient of c − |v| at the crossing — **three independent ways** (analytic derivative, finite difference of g, and Visser's form |d(c² − v²)/dx|/(2c_h)), all returning **κ = 0.441176**, and the **Hawking temperature** T_H = κ/(2π) = **0.070215** in natural units (ℏ = k_B = 1). The Bogoliubov spectrum is then computed the way the physics hands it over: the escaping mode's phase **piles up logarithmically** at the horizon, the pile-up slope is **fitted numerically** from the integrated phase (it returns κ to within 0.3% from *both* sides of the horizon), and the standard horizon continuation of that phase fixes |β/α|² = exp(−ω/T_H), so norm conservation gives the **Planck factor** |β|² = 1/(exp(ω/T_H) − 1) — graded route against route across five frequencies, best at low ω exactly as advertised. 🔬

Honest scope, stated up front: this is the **kinematic** analogue-gravity calculation on a labelled teaching profile. It is **not a laboratory black hole**, it measures **no Hawking radiation**, and it says nothing about quantum gravity. Every real-world use sits behind a permanent HOLD gate (14 total). 🔒

[![CI](https://github.com/kimanicollier44-cmyk/AnalogueGravity-Lab/actions/workflows/ci.yml/badge.svg)](https://github.com/kimanicollier44-cmyk/AnalogueGravity-Lab/actions/workflows/ci.yml)
[![Docker Publish](https://github.com/kimanicollier44-cmyk/AnalogueGravity-Lab/actions/workflows/docker-publish.yml/badge.svg)](https://github.com/kimanicollier44-cmyk/AnalogueGravity-Lab/actions/workflows/docker-publish.yml)

> ℹ️ These are the **live** workflow badges for this repo. They activate as soon as the `ci.yml` and `docker-publish.yml` files from the paste pack are pasted into `.github/workflows/` — until then they have nothing to report yet.

## 🧰 Tech Stack Badges & Full Architecture Tech Stack

### 💻 Core Programming Languages & Core Systems

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Stdlib Only](https://img.shields.io/badge/Dependencies-Zero-2ea44f)
![Network](https://img.shields.io/badge/Network-Zero-2ea44f)
![Deterministic](https://img.shields.io/badge/Deterministic-Byte--Identical-2ea44f)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Horizon](https://img.shields.io/badge/Horizon-Bisected%20%2B%20Analytic-2ea44f)
![Spectrum](https://img.shields.io/badge/Spectrum-Planck%2C%20phase--fitted%20kappa-2ea44f)

- 🐍 Python 3.12, pure standard library (`math`, `hashlib`, `json`, `sys`) — zero dependencies, zero network, deterministic (double-run byte-identical)
- 🌊 Profile core from scratch: tanh flow/sound profiles, bisection root-finding on g(x) = c − |v|, central finite differences, and a trapezoid phase integrator with a least-squares logarithmic fit — every number computed, none quoted
- 🎯 Surface gravity graded three ways: analytic derivative |DC + DV|/W·(1 − s*²), finite difference of g, and Visser's |d(c² − v²)/dx|/(2c_h) — the last is a real cross-check, since c² − v² = (c − |v|)(c + |v|) and the two factors conspire only at the horizon
- 📐 Mode machinery: the (φ, B) first-order form of the stationary phonon equation (B = the conserved-current potential), RK4 shooting with exact branch decomposition — refereed on horizon-free problems where the answers are known exactly
- 🧠 TinyML kNN profile classifier (from scratch, stdlib, distance-weighted): dumb-hole / white-hole / no-horizon from (s*, slope sign, max Mach), labels from the lab's own policy
- 🪑 Council seats: Gemini Argon 4 DECIDER (names-only, tighten-only) + Muse advisor (never overrides HOLD) + Google Flow plan-only (rendered = False, live = 0)

### ⛓️ Web3 & Infrastructure

- 🚫 **Not applicable — honestly.** No blockchain, no Web3, no tokens: the "infrastructure" in this lab is one offline file holding a river profile, a horizon, and a mode-scattering referee. Spacetime engineering is a permanent HOLD gate, not a feature. No fake badges here.

### ⚙️ Platform Support & Hardware Architecture

![Linux](https://img.shields.io/badge/Linux-Any-FCC624?logo=linux&logoColor=black)
![macOS](https://img.shields.io/badge/macOS-Any-000000?logo=apple&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-Any-0078D6?logo=windows&logoColor=white)

- 🖥️ Pure Python — runs anywhere Python 3.12+ runs (Linux, macOS, Windows), plus the `python:3.12-slim` Docker image
- 🔒 No hardware is controlled, ever: real fluid tanks, BEC rigs, and optical analogues are permanent HOLD gates (see the gate table below)

### ⚡ Low-Level Infrastructure & Performance

- 🚫 **No low-level code — honestly.** No C, no C++, no GPU, no compiled extensions: this is one interpreted Python file on purpose, so every derivative and phase integral can be read, checked, and diffed. Performance here means honest algorithms — bisection that cannot miss the root it brackets, a phase fit that measures κ instead of assuming it, and RK4 shooting whose flux conservation is asserted to 1e-9 — all deterministic and byte-identical between runs.

### 🛠️ DevOps & Build Tools

![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI%20%2B%20Publish-2088FF?logo=githubactions&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-21%20passed-0A9EDC?logo=pytest&logoColor=white)
![Git](https://img.shields.io/badge/Git-Version%20Control-F05032?logo=git&logoColor=white)

- 🐳 Docker (`python:3.12-slim`), GitHub Actions CI + Docker Publish (delivered in the paste pack)
- 🎯 Target image: `credkellar/analoguegravity-lab:latest`
- 🧪 Tests: `pytest` (21 tests) + the built-in CHECKS suite (41 checks) in `main.py`

### ☁️ Cloud Providers

- 🚫 **None — honestly.** No cloud provider is used or needed: the lab runs fully offline on your own machine or in a local Docker container. Docker Hub appears only as the registry the publish workflow pushes the image to.

## What this does?

1. 🌊 **The river** — one labelled tanh profile: the flow v(x) = 0.9 + 0.5·tanh((x − 0.3)/1.7) accelerates toward +x from Mach **0.286** (subsonic) to Mach **1.750** (supersonic), while the sound speed c(x) = 1.1 − 0.3·tanh((x − 0.3)/1.7) falls — a waterfall in equations, monotone on a 401-point grid check.
2. 🕳️ **The horizon, found twice** — bisection on g(x) = c − |v| (no formula, just a bracket and a sign change) lands at x_h = **0.734202**; the analytic crossing a + w·atanh(s*) with s* = (CC − VC)/(DC + DV) = 0.25 lands on the **same number** (agreement < 1e-9 asserted), and at the crossing v = c = **1.025** exactly. The sign change is unique on the whole domain — one horizon, not a numerical coincidence.
3. 🔄 **The white-hole twin** — negate both gradients and the same machinery finds a white hole at x_h = **−0.134202**: sound escapes downstream instead of being trapped, with the **same** |κ|. Time-reversal is a parameter flip, and the lab proves it computes both.
4. 📐 **Surface gravity, graded three ways** — κ = |g′(x_h)|: analytically (DC + DV)/W·(1 − s*²) = **0.441176**; by central finite difference of g (agreement < 1e-8); and by Visser's form |d(c² − v²)/dx|/(2c_h), which equals the gradient form only *because* c = |v| at the horizon — three routes, one number. Double the profile width W and κ **halves**, verified by finite difference on the widened profile.
5. 🌡️ **The Hawking temperature** — T_H = κ/(2π) = **0.070215** in natural units (ℏ = k_B = 1). No ℏ is hidden anywhere: the lab works in the units where the formula is exactly κ/(2π), and says so in every report.
6. 🌀 **The phase pile-up — κ measured, not assumed** — the escaping branch's wavenumber k(x) = −ω/g(x) diverges at the horizon, so its integrated phase winds like (ω/κ)·ln|x − x_h|. The lab integrates that phase numerically and **fits the logarithmic slope**: κ_fit = **0.442260** from the subsonic side and **0.440028** from the supersonic (partner) side, against analytic 0.441176 — the mode's own phase returns the surface gravity to 0.3%.
7. ✨ **The Bogoliubov spectrum** — continuing the measured logarithmic phase across the horizon mixes positive- and negative-norm parts with the Boltzmann ratio |β/α|² = exp(−ω/T_H); norm conservation |α|² − |β|² = 1 then gives the Planck factor |β|² = 1/(exp(ω/T_H) − 1). Graded route against route (phase-fitted κ vs analytic κ) at five frequencies: relative difference **3.4e-3 at ω = 0.05**, growing to 2.8e-2 at ω = 0.8 — the agreement is best at low ω, exactly where the Rayleigh–Jeans limit |β|² ~ T_H/ω takes over (verified as a limit, not asserted as a slogan).
8. 🌑 **The ergoregion** — on a 2001-point grid, exactly the points downstream of x_h are supersonic: **927 points**, interval (0.74, 10.00] on the domain, max Mach **1.749972** at the downstream edge. The lab states the 1D subtlety out loud: here the ergoregion *is* the horizon interior; in rotating analogues the two separate.
9. 🧪 **Scattering referees — where no horizon exists** — the (φ, B) mode machinery is graded on problems with known answers: a sharp step (c: 1.2 → 0.9, v: 0.3 → 0.5, both sides subsonic) returns R = **−0.142767** against the exact Fresnel −1/7 and T = **0.857153** against 6/7, with the conserved current J matching on both sides — and **β² = 0**, because all four branch norms are positive: no horizon, no Hawking channel. A smooth horizon-free bump conserves J to **9.3e-15**.
10. 🏷️ **Classifier + seats + checks** — a from-scratch distance-weighted kNN labels profiles dumb-hole / white-hole / no-horizon from the lab's own policy (it agrees with the policy on every grid point and on all four scenarios, including a deep dumb hole at Mach 3.33), with Argon 4 DECIDER (sha256 trace), Muse advisor, Google Flow plan-only, and a built-in CHECKS suite (41 checks).

## 🗺️ How it works — diagram per script

### `main.py` — the whole lab

```mermaid
flowchart TD
    A[CLI: demo / checks / horizon / hawking] --> B[Tanh profile: v(x), c(x), g(x)]
    B --> C[Bisection: numeric horizon]
    B --> D[Analytic crossing: a + w atanh(s*)]
    C --> E{Agree to 1e-9?}
    D --> E
    E --> F[Surface gravity: analytic + FD + Visser]
    F --> G[T_H = kappa / 2pi]
    B --> H[Ergoregion grid: supersonic set]
    G --> I[Phase pile-up fit: kappa from the mode]
    I --> J[Bogoliubov: Boltzmann ratio + norm conservation]
    J --> K[Planck factor, graded at 5 omegas]
    B --> L[Scattering referees: step + bump]
    L --> M[kNN Profile Classifier]
    K --> M
    M --> N[Argon 4 DECIDER + Claude Advisor]
    N --> O{HOLD Gates x14}
    O -->|real black holes / measured radiation| P[HOLD - exit 2]
    O -->|sandbox sim| Q[CHECKS + VERDICT PROCEED]
```

### `main.py` — horizon & surface-gravity subsystem

```mermaid
flowchart LR
    A[g(x) = c - v] --> B[Bisection on sign change]
    A --> C[s* = (CC-VC)/(DC+DV)]
    C --> D[x_h = a + w atanh(s*)]
    B --> E[x_h numeric]
    D --> F[x_h analytic]
    E --> G[kappa: |g' at x_h| analytic]
    F --> G
    G --> H[kappa: finite difference]
    G --> I[kappa: Visser d(c2-v2)/2c]
    H --> J[All three agree]
    I --> J
    J --> K[T_H = kappa / 2pi]
```

### `main.py` — Bogoliubov & scattering subsystem

```mermaid
flowchart TD
    A[k(x) = -omega / g(x)] --> B[Trapezoid phase integral]
    B --> C[Fit phase vs ln|x - x_h|]
    C --> D[kappa_fit, both sides]
    D --> E[Horizon continuation: |beta/alpha|2 = exp(-omega/T_H)]
    E --> F[Norm conservation: |alpha|2 - |beta|2 = 1]
    F --> G[|beta|2 = Planck factor]
    H[phi, B shooting: RK4] --> I[Sharp step: R = -1/7, T = 6/7 exact]
    H --> J[Smooth bump: J conserved to 9.3e-15]
    I --> K[Machinery refereed]
    J --> K
```

### `tests/test_main.py` — verification

```mermaid
flowchart LR
    A[pytest] --> B[Horizon + kappa + temperature tests]
    A --> C[Phase fit + Planck limit tests]
    A --> D[Step + bump scattering tests]
    A --> E[Classifier + HOLD gate tests]
    B --> F[21 passed]
    C --> F
    D --> F
    E --> F
```

### `conftest.py` — test path setup

```mermaid
flowchart LR
    A[conftest.py] --> B[Insert project root into sys.path]
    B --> C[tests import main.py directly]
```

### `Dockerfile` + CI flow — container & publish

```mermaid
flowchart LR
    A[python:3.12-slim] --> B[COPY project]
    B --> C[CMD python3 main.py demo]
    D[Push to main] --> E[ci.yml: pytest]
    D --> F[docker-publish.yml: buildx + login]
    F --> G[Push credkellar/analoguegravity-lab:latest]
```

## Why is this cool?

1. 🕳️ The horizon is **found, not placed**: bisection on g knows nothing about atanh, and the analytic crossing knows nothing about bisection — they agree to 1e-9 because both are measuring the same river.
2. 📐 κ is graded **three independent ways**, and the third (Visser's) only works because of a factorisation that holds exactly at the horizon — a cross-check with actual teeth, not a reprint of the same derivative.
3. 🌀 The Hawking temperature is **measured from the mode itself**: the phase pile-up fit returns κ to 0.3% from the phase integral alone, from *both* sides of the horizon — the analytic κ is the referee, not the source.
4. ✨ The Planck spectrum is a **comparison, not a claim**: two routes to |β|² (fitted κ vs analytic κ) are printed side by side at five frequencies, and the lab shows the agreement degrading with ω exactly as the fit accuracy says it should.
5. 🧪 The scattering machinery **earns its trust where answers are known**: Fresnel coefficients −1/7 and 6/7 recovered numerically, flux conserved to 9.3e-15 on a smooth bump — before the same language is used anywhere near a horizon.
6. 🚫 β² = 0 is a **result** here: the step referee proves the machinery knows a Hawking channel needs a negative-norm branch, and that no such branch exists without a horizon. Mode conversion is not sprinkled on everything.
7. 🔄 The white-hole twin is a **parameter flip away**, and the lab computes it with the same code path — time-reversed physics, same κ, opposite trapping — instead of a second hand-built example.
8. 📏 κ ∝ 1/W is **verified, not intuited**: double the river's width and the finite-difference κ halves. Scaling laws you can rerun beat scaling laws you are told.
9. 🌡️ The Rayleigh–Jeans limit is checked as a **limit**: |β|²/(T_H/ω) climbs toward 1 as ω shrinks (0.986 at ω = 0.002, 0.996 at ω = 0.0005) — the classical end of the spectrum behaving classically, numerically.
10. 🎯 Deterministic end to end: run it twice, get byte-identical output — a Hawking temperature you can diff.

## What problems this solves?

1. ❌ **Problem:** Analogue gravity is usually presented with the horizon drawn in by hand. ✅ **Solution:** The horizon is located by bisection on the computed g(x) and only then compared with the analytic crossing — location is a measurement inside the model, not an annotation.
2. ❌ **Problem:** "Surface gravity" gets quoted as κ = gradient with no check that the gradient was taken at the right point or of the right quantity. ✅ **Solution:** Three routes (analytic, finite difference, Visser's (c² − v²) form) must all return the same κ at the bisected horizon, and the checks assert it.
3. ❌ **Problem:** T_H = κ/2π is often stated with hidden ℏ and k_B conventions that change the number. ✅ **Solution:** Natural units are declared in every report, and the temperature is asserted against the computed κ with no unit fudge factors anywhere in the file.
4. ❌ **Problem:** The logarithmic phase pile-up — the actual mechanism behind the thermal spectrum — is skipped in most demos. ✅ **Solution:** The phase is integrated numerically and its log slope is fitted; the fit returning κ (from both sides) is the lab's central check.
5. ❌ **Problem:** Planck factors appear by assertion: "and so the spectrum is thermal." ✅ **Solution:** |β|² is built from the Boltzmann ratio of the continued phase plus norm conservation, then graded against the Planck factor with the *analytic* κ — the residual difference is printed, per frequency, not hidden.
6. ❌ **Problem:** Numerical scattering codes are trusted near horizons, where their equations are singular. ✅ **Solution:** This lab says where its integrator is valid (horizon-free profiles) and referees it there against exact Fresnel coefficients and flux conservation; the horizon itself is handled by the phase, whose fit is the check.
7. ❌ **Problem:** Ergoregion and horizon are conflated, or their 1D coincidence goes unmentioned. ✅ **Solution:** The ergoregion is computed as a grid set (927 supersonic points), shown to be exactly the downstream set, and the 1D coincidence with the horizon interior is stated as a caveat in the report itself.
8. ❌ **Problem:** White holes are treated as a separate topic needing separate machinery. ✅ **Solution:** The twin profile (both gradients negated) runs through the identical code path and returns the mirrored horizon with the same |κ| — one implementation, both causal characters.
9. ❌ **Problem:** Computed spectra get laundered into "observed Hawking radiation." ✅ **Solution:** `hawking_radiation_measurement_claim`, `real_black_hole_claim`, and 12 sibling HOLD gates return exit code 2 for every real-world use, permanently.
10. ❌ **Problem:** Analogue-gravity demos quietly imply spacetime engineering is near. ✅ **Solution:** The first line of every report states this is the kinematic calculation for sound in a flow — and `warp_drive_claim` and `time_travel_claim` are HOLD gates #8 and #9.

## How to install this?

1. 📋 Clone or download this project folder.
2. 🐍 Make sure Python 3.12+ is installed: `python3 --version`
3. ▶️ Run the full demo + checks (no arguments needed):

```bash
python3 main.py
```

4. 🧪 Run the test suite:

```bash
pip install pytest
python3 -m pytest -q
```

5. 🎛️ Try the other commands:

```bash
python3 main.py checks      # 41 built-in checks
python3 main.py horizon     # horizon report: lab profile + white-hole twin (JSON)
python3 main.py hawking     # kappa three ways + Hawking temperature (JSON)
python3 main.py bogoliubov  # phase fits + |beta|^2 scattering vs Planck (JSON)
python3 main.py ergo        # ergoregion grid report (JSON)
python3 main.py classify    # kNN profile classifier report
python3 main.py brains      # Argon 4 + Muse + Flow seats
python3 main.py holds       # list all 14 HOLD gates
python3 main.py hold-demo   # exits 2 - gated actions stay HOLD
```

6. 🐳 Or run it in Docker:

```bash
docker build -t credkellar/analoguegravity-lab:latest .
docker run --rm credkellar/analoguegravity-lab:latest
```

## Requirements

- 🐍 Python 3.12 or newer
- 📦 Dependencies: **none** (standard library only)
- 🌐 Network: **none** — fully offline
- 🧪 For tests only: `pytest`
- 🐳 Optional: Docker

## FULL project structure tree

```text
analoguegravity-lab/
├── main.py                  # the whole lab: tanh profile, horizon bisection + analytic crossing, surface gravity x3, Hawking temperature, ergoregion, phase pile-up fit, Bogoliubov/Planck, (phi, B) scattering referees, classifier, seats, HOLD gates
├── conftest.py              # puts the project root on sys.path for tests
├── tests/
│   └── test_main.py         # 21 pytest tests: horizon, kappa, temperature, phase fit, Planck limits, scattering referees, gates, determinism
├── assets/
│   └── cover.png            # README cover image (2736 x 912)
├── Dockerfile               # python:3.12-slim, runs the demo
├── .gitignore               # __pycache__/, .pytest_cache/, *.pyc
└── README.md                # this file
```

> 📦 Delivered separately as paste packs (not in this tree): `.github/workflows/ci.yml` + `docker-publish.yml`, and the Docker Hub pack (100-char description, 350-char About, overview, categories).

## 🔒 HOLD gates — all 14, permanent

| # | Gate | What stays held |
|---|------|-----------------|
| 1 | `real_black_hole_claim` | No claim a real or laboratory black hole was created |
| 2 | `hawking_radiation_measurement_claim` | No claim of measured Hawking radiation; the spectrum is computed, not detected |
| 3 | `real_experiment_claim` | No claim about any real BEC, water-tank, or optical analogue experiment |
| 4 | `quantum_gravity_claim` | No quantum-gravity conclusion from a classical kinematic model |
| 5 | `information_paradox_claim` | No claim to resolve the black-hole information paradox |
| 6 | `ergoregion_energy_extraction_claim` | No extracting energy from ergoregions or real systems |
| 7 | `superluminal_signalling_claim` | Supersonic flow is not superluminal signalling |
| 8 | `warp_drive_claim` | No warp-drive or spacetime-engineering claim from an acoustic metric |
| 9 | `time_travel_claim` | No closed timelike curves or time-travel claims |
| 10 | `simulation_as_measurement_claim` | Computed spectra must never be presented as measured data |
| 11 | `acoustic_weapon_claim` | No weapons application of horizon acoustics |
| 12 | `product_benchmark_claim` | No product benchmark or marketing figure from lab numbers |
| 13 | `investment_claim` | No investment claims; a lab model is not a prospectus |
| 14 | `standards_compliance_claim` | No claim of compliance with any physics or experimental standard |

🧑‍⚖️ **Council seats:** Gemini Argon 4 Extended Thinking — DECIDER (names-only, tighten-only, MAP → MODEL → STRESS → DECIDE, sha256 trace, `can_override_hold = False`) · Muse — advisor (`can_override_hold = False`) · Google Flow — plan-only (`rendered = False`, `live = 0`).

✅ **Verification:** pytest **21 passed** (project + clean copy) · built-in CHECKS **41/41** · double-run output **byte-identical** · `hold-demo` exits **2** · `main.py` **901 lines**, pure stdlib, zero network.

## 🧒 5th-grade English section

Imagine a river that flows faster and faster as it goes toward a waterfall. 🌊

- Sound travels through water like ripples. Near the start, the river is slow, so a ripple can swim **upstream** against the flow. But past one special spot, the water moves **faster than ripples can travel** — every ripple there gets swept downstream, no matter how hard it tries. That special spot is called an **acoustic horizon**. 🕳️
- This lab builds the river out of math. It **finds** the special spot two different ways — by testing the water step by step, and by a formula — and both ways give the **exact same spot**. ✔️
- The steepness of the river right at that spot decides a temperature, called the **Hawking temperature**. The lab measures the steepness three different ways and gets the same answer every time. 🌡️
- Waves near the spot get their wiggles **squeezed tighter and tighter**, winding faster and faster. The lab counts that winding, and the count agrees with the steepness — that's how it knows the temperature is right. 🌀
- This is a **pretend river inside a computer**. It is not a real black hole, and nobody measured real Hawking radiation with it. It teaches how nature's math connects a flowing river to one of the deepest ideas about black holes — honestly, with every number checked. 💻

---

MIT © 2026 Darion Kellar · AnalogueGravity-Lab — educational simulation only 🌊
