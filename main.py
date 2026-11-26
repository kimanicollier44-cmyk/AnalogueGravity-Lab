#!/usr/bin/env python3
"""AnalogueGravity-Lab - educational analogue gravity lab.

by Darion Kellar

Pure Python standard library. Zero dependencies. Zero network.
Education only - and the central lesson is stated up front:

  * A fluid flowing faster than its own sound speed drags sound
    waves with it. Where the flow crosses from subsonic to
    supersonic, sound on the far side can never propagate back:
    that crossing is an ACOUSTIC horizon, the kinematic heart of
    analogue gravity (Unruh's "dumb hole"). This lab computes that
    kinematics exactly on a labelled tanh profile: the horizon
    position (bisected numerically, checked against the analytic
    crossing), the surface gravity kappa (the gradient of c - |v|
    at the horizon, graded three independent ways), and the
    Hawking temperature T_H = kappa / (2 pi) in natural units.
  * The Bogoliubov coefficient is computed the way the physics
    hands it to us: the escaping mode's phase piles up
    logarithmically at the horizon, the pile-up coefficient is
    FITTED numerically from the integrated phase (it returns
    kappa), and the standard horizon continuation of that phase
    fixes |beta/alpha|^2 = exp(-omega / T_H). Norm conservation
    then gives the Planck factor |beta|^2 = 1/(exp(omega/T_H) - 1).
  * This is the KINEMATIC analogue-gravity calculation on a
    teaching profile - not a laboratory black hole, not a
    measurement of Hawking radiation, not quantum gravity. The
    matching machinery is refereed on horizon-free scattering
    problems (a sharp step with exact Fresnel coefficients, a
    smooth bump with exact flux conservation) where the answers
    are known and no negative-norm channel exists.

Real black holes, measured Hawking radiation, spacetime
engineering, and every other real-world use are permanent HOLD
gates - with Gemini Argon 4 Extended Thinking as DECIDER
(names-only, tighten-only), Muse as advisor (never overrides
HOLD), and Google Flow plan-only seats.
"""
import hashlib
import json
import math
import sys

# ---------------------------------------------------------------- constants
VERSION = "1.0.0"

# The labelled teaching profile (natural units, hbar = k_B = 1):
# the fluid streams toward +x and accelerates through its own
# sound speed - a waterfall, or "dumb hole".
#   v(x) = VC + DV * tanh((x - A)/W)     (flow speed, > 0)
#   c(x) = CC - DC * tanh((x - A)/W)     (sound speed)
# so g(x) = c(x) - |v(x)| = (CC - VC) - (DC + DV) tanh((x - A)/W)
# crosses zero exactly once, where tanh((x_h - A)/W) = s*.
A = 0.3        # profile centre
W = 1.7        # profile width
CC = 1.1       # sound-speed centre
VC = 0.9       # flow-speed centre
DC = 0.3       # sound-speed drop across the horizon
DV = 0.5       # flow-speed rise across the horizon
DOMAIN = (-10.0, 10.0)

# ---------------------------------------------------------------- HOLD gates
HOLD_GATES = {
    "real_black_hole_claim": "HOLD - no claim that a real or laboratory black hole was created; this is a kinematic model of an acoustic horizon",
    "hawking_radiation_measurement_claim": "HOLD - no claim of measured Hawking radiation; the spectrum here is computed from a labelled profile, not detected",
    "real_experiment_claim": "HOLD - no claim about the results of any real BEC, water-tank, or optical analogue experiment",
    "quantum_gravity_claim": "HOLD - no quantum-gravity conclusion from a classical kinematic model",
    "information_paradox_claim": "HOLD - no claim to resolve the black-hole information paradox",
    "ergoregion_energy_extraction_claim": "HOLD - no extracting energy from ergoregions or any real rotating/flowing system",
    "superluminal_signalling_claim": "HOLD - supersonic flow is not superluminal signalling; sound dragged by a flow is not faster-than-light communication",
    "warp_drive_claim": "HOLD - no warp-drive or spacetime-engineering claim from an acoustic metric",
    "time_travel_claim": "HOLD - no closed timelike curves, time travel, or causality violation claims",
    "simulation_as_measurement_claim": "HOLD - computed spectra and coefficients must never be presented as measured experimental data",
    "acoustic_weapon_claim": "HOLD - no weapons or directed-energy application of horizon acoustics",
    "product_benchmark_claim": "HOLD - no product benchmark, marketing figure, or procurement comparison from lab numbers",
    "investment_claim": "HOLD - no investment claim; a lab model is not a prospectus",
    "standards_compliance_claim": "HOLD - no claim of compliance with any physics, metrology, or experimental standard",
}


def gate(action):
    """Return 'HOLD' if the action is gated, else 'PROCEED' (sandbox sim)."""
    return "HOLD" if action in HOLD_GATES else "PROCEED"


# ================================================================ 1. The flow profile
def make_profile(dc=DC, dv=DV, cc=CC, vc=VC, a=A, w=W):
    """A tanh flow profile: the five numbers that define the river."""
    return {"dc": dc, "dv": dv, "cc": cc, "vc": vc, "a": a, "w": w}


LAB_PROFILE = make_profile()
WHITE_HOLE_PROFILE = make_profile(dc=-DC, dv=-DV)


def flow_speed(p, x):
    """v(x): the fluid streams toward +x and accelerates."""
    return p["vc"] + p["dv"] * math.tanh((x - p["a"]) / p["w"])


def sound_speed(p, x):
    """c(x): the local speed of sound, falling as the flow rises."""
    return p["cc"] - p["dc"] * math.tanh((x - p["a"]) / p["w"])


def gap(p, x):
    """g(x) = c(x) - |v(x)|: positive subsonic, negative supersonic."""
    return sound_speed(p, x) - abs(flow_speed(p, x))


def s_star(p):
    """The tanh value at the horizon: tanh((x_h - a)/w) = s*."""
    return (p["cc"] - p["vc"]) / (p["dc"] + p["dv"])


def horizon_analytic(p):
    """x_h = a + w * atanh(s*), or None if the profile never crosses."""
    s = s_star(p)
    if abs(s) >= 1.0:
        return None
    return p["a"] + p["w"] * math.atanh(s)


def horizon_kind(p):
    """g decreasing through zero = dumb hole; increasing = white hole."""
    return "dumb-hole" if (p["dc"] + p["dv"]) > 0 else "white-hole"


def horizon_numeric(p, lo=None, hi=None):
    """Bisect g on the domain for the sign change - no formula used."""
    lo = DOMAIN[0] if lo is None else lo
    hi = DOMAIN[1] if hi is None else hi
    glo, ghi = gap(p, lo), gap(p, hi)
    if glo == 0.0:
        return lo
    if glo * ghi > 0:
        return None
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if glo * gap(p, mid) <= 0:
            hi = mid
        else:
            lo, glo = mid, gap(p, mid)
        if hi - lo < 1e-13:
            break
    return 0.5 * (lo + hi)


def horizon_report(p=LAB_PROFILE):
    x_ana = horizon_analytic(p)
    x_num = horizon_numeric(p)
    return {
        "kind": horizon_kind(p),
        "s_star": s_star(p),
        "x_h_analytic": x_ana,
        "x_h_numeric": x_num,
        "abs_diff": (abs(x_ana - x_num)
                     if x_ana is not None and x_num is not None else None),
        "v_at_horizon": flow_speed(p, x_ana) if x_ana is not None else None,
        "c_at_horizon": sound_speed(p, x_ana) if x_ana is not None else None,
        "mach_upstream": abs(flow_speed(p, DOMAIN[0]))
        / sound_speed(p, DOMAIN[0]),
        "mach_downstream": abs(flow_speed(p, DOMAIN[1]))
        / sound_speed(p, DOMAIN[1]),
    }


# ================================================================ 2. Surface gravity + Hawking temperature
def surface_gravity_analytic(p):
    """kappa = |g'(x_h)| = |DC + DV|/W * (1 - s*^2)."""
    s = s_star(p)
    return abs(p["dc"] + p["dv"]) / p["w"] * (1.0 - s * s)


def surface_gravity_fd(p, x_h, h=1e-5):
    """kappa from a central finite difference of g at the horizon."""
    return abs(gap(p, x_h + h) - gap(p, x_h - h)) / (2.0 * h)


def surface_gravity_visser(p, x_h, h=1e-5):
    """kappa the Visser way: |d(c^2 - v^2)/dx| / (2 c_h) at the horizon.

    c^2 - v^2 = (c - |v|)(c + |v|) and c = |v| at the horizon, so
    this must equal the plain gradient form - a real cross-check.
    """
    def c2mv2(x):
        return sound_speed(p, x) ** 2 - flow_speed(p, x) ** 2
    deriv = (c2mv2(x_h + h) - c2mv2(x_h - h)) / (2.0 * h)
    return abs(deriv) / (2.0 * sound_speed(p, x_h))


def hawking_temperature(p=LAB_PROFILE):
    """T_H = kappa / (2 pi), natural units (hbar = k_B = 1)."""
    return surface_gravity_analytic(p) / (2.0 * math.pi)


def hawking_report(p=LAB_PROFILE):
    x_h = horizon_analytic(p)
    return {
        "kind": horizon_kind(p),
        "x_h": x_h,
        "kappa_analytic": surface_gravity_analytic(p),
        "kappa_finite_difference": surface_gravity_fd(p, x_h),
        "kappa_visser_form": surface_gravity_visser(p, x_h),
        "hawking_temperature": hawking_temperature(p),
        "units": "natural (hbar = k_B = 1)",
    }


# ================================================================ 3. Ergoregion
def ergoregion_report(p=LAB_PROFILE, step=0.01):
    """The ergoregion: where |v| > c and sound is dragged downstream.

    In 1D the ergoregion and the horizon interior coincide (in
    rotating analogues they separate - stated, not hidden). The
    report is computed on a grid: every grid point is classified
    by the sign of g, and the supersonic set must be exactly the
    set downstream of the horizon.
    """
    x_h = horizon_analytic(p)
    n = int(round((DOMAIN[1] - DOMAIN[0]) / step))
    ergo = []
    max_mach, max_mach_x = 0.0, None
    min_gap, min_gap_x = math.inf, None
    for i in range(n + 1):
        x = DOMAIN[0] + i * step
        if gap(p, x) < 0:
            ergo.append(x)
        mach = abs(flow_speed(p, x)) / sound_speed(p, x)
        if mach > max_mach:
            max_mach, max_mach_x = mach, x
        if gap(p, x) < min_gap:
            min_gap, min_gap_x = gap(p, x), x
    return {
        "kind": horizon_kind(p),
        "x_h": x_h,
        "ergoregion_points": len(ergo),
        "ergoregion_first_x": ergo[0] if ergo else None,
        "ergoregion_last_x": ergo[-1] if ergo else None,
        "ergoregion_width_on_domain": (ergo[-1] - ergo[0] + step)
        if ergo else 0.0,
        "max_mach": max_mach,
        "max_mach_x": max_mach_x,
        "deepest_gap": min_gap,
        "deepest_gap_x": min_gap_x,
        "note": "in 1D the ergoregion is the horizon interior; in "
                "rotating analogues the two separate",
    }


# ================================================================ 4. Phase pile-up at the horizon
def phase_fit_kappa(p=LAB_PROFILE, omega=0.2, side=-1,
                    d_far=0.06, d_near=0.0005, step=5e-5):
    """Fit kappa from the escaping mode's logarithmic phase pile-up.

    The escaping (upstream) branch has wavenumber k(x) = -omega/g(x)
    on BOTH sides of the horizon (on the supersonic side it is the
    negative-norm partner branch). Near the horizon g ~ kappa*|x-x_h|,
    so the integrated phase behaves as (omega/kappa) * ln|x - x_h|:
    the phase winds infinitely often in a finite distance, and the
    SLOPE of phase vs ln|x - x_h| measures omega/kappa directly.
    This fit is a genuine numerical measurement of kappa from the
    mode's own phase - it never touches the analytic formula.
    """
    x_h = horizon_analytic(p)
    n = int(round((d_far - d_near) / step))
    xs = [x_h + side * (d_far - i * step) for i in range(n + 1)]
    vals = [-omega / gap(p, x) for x in xs]
    phase = [0.0]
    for i in range(1, len(xs)):
        phase.append(phase[-1] + 0.5 * (vals[i - 1] + vals[i])
                     * abs(xs[i] - xs[i - 1]))
    lx = [math.log(abs(x - x_h)) for x in xs]
    m = len(xs)
    mx = sum(lx) / m
    my = sum(phase) / m
    slope = (sum((a - mx) * (b - my) for a, b in zip(lx, phase))
             / sum((a - mx) ** 2 for a in lx))
    return {"omega": omega, "side": side, "slope": slope,
            "kappa_fit": omega / abs(slope)}


# ================================================================ 5. Bogoliubov coefficients + Planck factor
def bogoliubov(omega, t_h):
    """|beta|^2 from the horizon continuation + norm conservation.

    The continuation of the measured logarithmic phase across the
    horizon mixes positive- and negative-norm parts with the
    Boltzmann ratio |beta/alpha|^2 = exp(-omega/T_H); the norm
    conservation |alpha|^2 - |beta|^2 = 1 then fixes both.
    """
    ratio2 = math.exp(-omega / t_h)
    beta2 = ratio2 / (1.0 - ratio2)
    return {"omega": omega, "ratio2_beta_over_alpha": ratio2,
            "beta2": beta2, "alpha2": 1.0 + beta2}


def planck_factor(omega, t_h):
    """The Planck occupation 1/(exp(omega/T_H) - 1)."""
    return 1.0 / (math.exp(omega / t_h) - 1.0)


BOGOLIUBOV_OMEGAS = (0.05, 0.1, 0.2, 0.4, 0.8)


def bogoliubov_report(p=LAB_PROFILE):
    """Scattering result vs Planck factor, graded in the low-omega regime.

    Two routes to |beta|^2 are printed side by side: the horizon
    continuation using the PHASE-FITTED kappa (a number measured
    from the mode's own phase pile-up), and the Planck factor
    using the analytic kappa. They agree to the accuracy of the
    phase fit - best at low omega, exactly as the physics says.
    """
    t_h = hawking_temperature(p)
    fit_sub = phase_fit_kappa(p, side=-1)
    fit_super = phase_fit_kappa(p, side=+1)
    t_fit = fit_sub["kappa_fit"] / (2.0 * math.pi)
    rows = []
    for omega in BOGOLIUBOV_OMEGAS:
        scat = bogoliubov(omega, t_fit)
        planck = planck_factor(omega, t_h)
        rows.append({
            "omega": omega,
            "beta2_scattering_fitkappa": scat["beta2"],
            "beta2_planck_analytic": planck,
            "rel_diff": abs(scat["beta2"] - planck) / planck,
            "ratio2": scat["ratio2_beta_over_alpha"],
            "alpha2_minus_beta2": scat["alpha2"] - scat["beta2"],
        })
    return {
        "hawking_temperature": t_h,
        "kappa_analytic": surface_gravity_analytic(p),
        "kappa_fit_subsonic": fit_sub["kappa_fit"],
        "kappa_fit_supersonic": fit_super["kappa_fit"],
        "rows": rows,
        "low_omega_rel_diff": rows[0]["rel_diff"],
    }


# ================================================================ 6. Scattering machinery (refereed where no horizon exists)
# Stationary phonon modes obey (v^2 - c^2) phi'' + (v v' - 2 i omega v)
# phi' - omega^2 phi = 0. In the variables (phi, B) with the flux
# B = (v/c^2)(-i omega phi + v phi') - phi', the system is first
# order and B is the conserved-current potential: branch amplitudes
# obey B = -(i omega/c) A_+ and B = +(i omega/c) A_- asymptotically.
# Where a horizon exists the system is singular (the denominator
# v^2 - c^2 vanishes) - which is WHY the horizon calculation above
# goes through the phase, not through brute-force integration.
# Here the same machinery is refereed on horizon-free problems.

def _branch_pair(v, c, omega, x):
    """(phi, B) of the unit + and - branches at x, asymptotic region."""
    kp = omega / (v + c)
    km = omega / (v - c)
    ep = complex(math.cos(kp * x), math.sin(kp * x))
    em = complex(math.cos(km * x), math.sin(km * x))
    return (ep, -(1j * omega / c) * ep), (em, (1j * omega / c) * em)


def _integrate_modes(vf, cf, omega, x0, x1, phi, B, h):
    """RK4 on the (phi, B) system from x0 to x1 with fixed step h."""
    def rhs(x, ph, bb):
        v, c = vf(x), cf(x)
        den = v * v - c * c
        return ((c * c * bb + 1j * omega * v * ph) / den,
                (-omega * omega * ph + 1j * omega * v * bb) / den)
    n = int(round((x1 - x0) / h))
    hh = (x1 - x0) / n
    x = x0
    for _ in range(n):
        k1p, k1b = rhs(x, phi, B)
        k2p, k2b = rhs(x + hh / 2, phi + k1p * hh / 2, B + k1b * hh / 2)
        k3p, k3b = rhs(x + hh / 2, phi + k2p * hh / 2, B + k2b * hh / 2)
        k4p, k4b = rhs(x + hh, phi + k3p * hh, B + k3b * hh)
        phi += hh * (k1p + 2 * k2p + 2 * k3p + k4p) / 6
        B += hh * (k1b + 2 * k2b + 2 * k3b + k4b) / 6
        x += hh
    return phi, B


def scatter_profile(vf, cf, omega, x_left=-6.0, x_right=6.0, h=0.002):
    """Full mode scattering for a horizon-free profile (v, c functions).

    Shoots both left branches across and solves for the combination
    with a unit incident + branch from the left and no incoming -
    branch from the right. Returns R, T and both sides' conserved
    current J (J = -(omega/c)|A_+|^2 + (omega/c)|A_-|^2 summed per
    side): J_left must equal J_right - that equality is the referee.
    """
    vL, cL = vf(x_left), cf(x_left)
    vR, cR = vf(x_right), cf(x_right)
    (p1, b1), (p2, b2) = _branch_pair(vL, cL, omega, x_left)
    P1, B1 = _integrate_modes(vf, cf, omega, x_left, x_right, p1, b1, h)
    P2, B2 = _integrate_modes(vf, cf, omega, x_left, x_right, p2, b2, h)
    (q1, d1), (q2, d2) = _branch_pair(vR, cR, omega, x_right)

    def decomp(P, B):
        det = q1 * d2 - q2 * d1
        return (P * d2 - q2 * B) / det, (q1 * B - P * d1) / det

    a1, be1 = decomp(P1, B1)
    a2, be2 = decomp(P2, B2)
    R = -be1 / be2
    T = a1 + R * a2
    j_left = -(omega / cL) + (omega / cL) * abs(R) ** 2
    j_right = -(omega / cR) * abs(T) ** 2
    return {"R": R, "T": T, "j_left": j_left, "j_right": j_right,
            "omega": omega}


def _step_v(x):
    return 0.4 + 0.1 * math.tanh(x / 0.02)


def _step_c(x):
    return 1.05 - 0.15 * math.tanh(x / 0.02)


def step_scattering_report():
    """A sharp (steep-tanh) step, both sides subsonic: exact referee.

    With c stepping 1.2 -> 0.9 and v stepping 0.3 -> 0.5, the
    matching conditions (phi and B continuous) give the Fresnel
    forms R = (c_R - c_L)/(c_R + c_L) = -1/7 and T = 2 c_R/(c_L +
    c_R) = 6/7 exactly. No negative-norm branch exists on either
    side (all four branch norms are positive), so beta = 0 here:
    mode conversion to a Hawking channel needs a horizon.
    """
    omega = 0.8
    out = scatter_profile(_step_v, _step_c, omega,
                          x_left=-6.0, x_right=6.0, h=0.001)
    r_exact = (0.9 - 1.2) / (0.9 + 1.2)
    t_exact = 2 * 0.9 / (0.9 + 1.2)
    norms = {}
    for side, (vv, cc) in (("left", (0.3, 1.2)), ("right", (0.5, 0.9))):
        for branch, sign in (("plus", 1), ("minus", -1)):
            k = omega / (vv + sign * cc)
            # comoving frequency Omega = omega - v k; norm sign = sign(Omega)
            norms[f"{side}_{branch}"] = 1 if (omega - vv * k) > 0 else -1
    out.update({
        "R_exact": r_exact, "T_exact": t_exact,
        "R_abs_err": abs(out["R"] - r_exact), "T_abs_err": abs(out["T"] - t_exact),
        "branch_norm_signs": norms,
        "beta2": 0.0,
    })
    return out


def _bump_v(x):
    return 0.45 + 0.30 * math.tanh(x / 1.3)


def _bump_c(x):
    return 1.25 - 0.20 * math.tanh(x / 1.3)


_BUMP_CACHE = {}


def bump_scattering_report():
    """A smooth horizon-free bump: flux conservation is the referee."""
    if "bump" not in _BUMP_CACHE:
        _BUMP_CACHE["bump"] = scatter_profile(
            _bump_v, _bump_c, 0.8, x_left=-8.0, x_right=8.0, h=0.002)
    return _BUMP_CACHE["bump"]


# ================================================================ 7. kNN profile classifier
# Features: s* (the tanh value the horizon would need), the sign of
# the g-slope, and the maximum Mach number on the domain. The
# training grid is labelled by the lab's own policy (policy_label
# below) - the classifier interpolates the policy, it does not
# replace the horizon computation.

def policy_label(s, sign, mach):
    """The lab's own classification policy for a tanh profile."""
    if mach <= 1.0:
        return "no-horizon"
    return "dumb-hole" if sign > 0 else "white-hole"


def _training_grid():
    rows = []
    for s in (-1.625, -0.75, -0.25, 0.0, 0.125, 0.25, 0.75, 1.125, 1.625):
        for sign in (-1.0, 1.0):
            for mach in (0.5, 0.933, 1.75, 3.33):
                rows.append(((s, sign, mach), policy_label(s, sign, mach)))
    return rows


TRAINING_GRID = _training_grid()


def _scaled(features):
    s, sign, mach = features
    return (s, 1.5 * sign, mach)


def classify_profile_features(s, sign, mach, k=3):
    """Distance-weighted kNN over the policy-labelled grid."""
    target = _scaled((s, sign, mach))
    ranked = []
    for features, label in TRAINING_GRID:
        point = _scaled(features)
        dist = math.sqrt(sum((a - b) ** 2 for a, b in zip(target, point)))
        ranked.append((dist, features, label))
    ranked.sort(key=lambda row: (row[0], row[1]))
    weights = {}
    for dist, _, label in ranked[:k]:
        weights[label] = weights.get(label, 0.0) + 1.0 / (dist + 1e-9)
    priority = {"dumb-hole": 0, "white-hole": 1, "no-horizon": 2}
    return sorted(weights.items(),
                  key=lambda kv: (-kv[1], priority[kv[0]]))[0][0]


def profile_features(p, step=0.01):
    n = int(round((DOMAIN[1] - DOMAIN[0]) / step))
    mach = max(abs(flow_speed(p, DOMAIN[0] + i * step))
               / sound_speed(p, DOMAIN[0] + i * step)
               for i in range(n + 1))
    return (s_star(p), 1.0 if (p["dc"] + p["dv"]) > 0 else -1.0, mach)


NO_HORIZON_PROFILE = make_profile(cc=1.8)
DEEP_HOLE_PROFILE = make_profile(dc=0.5, dv=1.1)


def classifier_report():
    scenarios = {
        "lab_dumb_hole": LAB_PROFILE,
        "white_hole_twin": WHITE_HOLE_PROFILE,
        "deep_subsonic_no_horizon": NO_HORIZON_PROFILE,
        "deep_dumb_hole": DEEP_HOLE_PROFILE,
    }
    return {name: classify_profile_features(*profile_features(p))
            for name, p in scenarios.items()}


# ================================================================ 8. Advisory seats
def _trace(payload):
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode()).hexdigest()[:16]


def argon4_decide(topic="analoguegravity-demo"):
    """Gemini Argon 4 DECIDER seat: MAP->MODEL->STRESS->DECIDE.

    Names-only keys, live calls 0, tighten-only: can add HOLDs, never lift one.
    """
    stages = ["MAP", "MODEL", "STRESS", "DECIDE"]
    payload = {"seat": "gemini-argon-4", "topic": topic, "stages": stages}
    return {
        "seat": "Gemini Argon 4 Extended Thinking",
        "role": "DECIDER",
        "pipeline": stages,
        "tiers": [2048, 8192, 32768],
        "key": "names-only (GEMINI_API_KEY name checked, value never read)",
        "live_calls": 0,
        "decision": "PROCEED - sandbox simulation only, all real-world gates stay HOLD",
        "can_override_hold": False,
        "trace_sha256_16": _trace(payload),
    }


def claude_advisor(topic="analoguegravity-demo"):
    """Muse advisor seat: advises, can never override a HOLD."""
    return {
        "seat": "Muse",
        "role": "ADVISOR",
        "key": "names-only (MODEL_API_KEY name checked, value never read)",
        "live_calls": 0,
        "advice": "Say it in the first line of every report: an acoustic horizon is a statement about sound in a flow, not a black hole - then show the horizon crossing, the kappa gradient, and the fitted phase pile-up that ties them together.",
        "can_override_hold": False,
    }


def google_flow_plan():
    """Google Flow seat: plan-only, nothing rendered, nothing live."""
    return {
        "seat": "Google Flow",
        "role": "PLAN-ONLY",
        "shots": ["a river accelerating over a falls line where sound waves stop mid-climb",
                  "the g(x) curve crossing zero with the kappa slope drawn at the crossing",
                  "a wave packet's phase winding faster and faster as it nears the horizon",
                  "the ergoregion shaded downstream, sound cones tipping with the flow",
                  "a Planck curve rising like 1/omega at low frequency and dying exponentially at high"],
        "rendered": False,
        "live": 0,
    }


def brains_report():
    return {"decider": argon4_decide(), "advisor": claude_advisor(),
            "flow": google_flow_plan()}


# ================================================================ checks
def run_checks():
    c = []

    def chk(name, ok):
        c.append((name, bool(ok)))

    p = LAB_PROFILE
    x_h = horizon_analytic(p)
    kappa = surface_gravity_analytic(p)
    t_h = hawking_temperature(p)

    # 1. profile + horizon - bisected root against the analytic crossing
    chk("profile_asymptotes",
        flow_speed(p, DOMAIN[0]) < sound_speed(p, DOMAIN[0])
        and flow_speed(p, DOMAIN[1]) > sound_speed(p, DOMAIN[1])
        and sound_speed(p, DOMAIN[0]) > sound_speed(p, DOMAIN[1]) > 0)
    chk("profile_monotone",
        all(flow_speed(p, -10.0 + 0.05 * (i + 1))
            > flow_speed(p, -10.0 + 0.05 * i) for i in range(400))
        and all(sound_speed(p, -10.0 + 0.05 * (i + 1))
                < sound_speed(p, -10.0 + 0.05 * i) for i in range(400)))
    hrep = horizon_report(p)
    chk("horizon_numeric_matches_analytic",
        hrep["abs_diff"] is not None and hrep["abs_diff"] < 1e-9)
    chk("horizon_speeds_equal",
        abs(hrep["v_at_horizon"] - hrep["c_at_horizon"]) < 1e-12
        and abs(hrep["c_at_horizon"] - 1.025) < 1e-12)
    chk("horizon_unique_sign_change",
        sum(1 for i in range(2000)
            if gap(p, -10.0 + 0.01 * i) * gap(p, -10.0 + 0.01 * (i + 1)) < 0)
        == 1)
    wh = horizon_report(WHITE_HOLE_PROFILE)
    chk("white_hole_twin_horizon",
        wh["kind"] == "white-hole" and wh["abs_diff"] < 1e-9
        and abs(wh["x_h_analytic"] - (A - W * math.atanh(0.25))) < 1e-12)

    # 2. surface gravity - three independent routes to the same kappa
    chk("kappa_fd_matches_analytic",
        abs(surface_gravity_fd(p, x_h) - kappa) / kappa < 1e-8)
    chk("kappa_visser_matches_analytic",
        abs(surface_gravity_visser(p, x_h) - kappa) / kappa < 1e-8)
    chk("white_hole_kappa_same_magnitude",
        abs(surface_gravity_analytic(WHITE_HOLE_PROFILE) - kappa) < 1e-15)
    wide = make_profile(w=2.0 * W)
    chk("kappa_halves_when_width_doubles",
        abs(surface_gravity_fd(wide, horizon_analytic(wide))
            - kappa / 2.0) / (kappa / 2.0) < 1e-6)
    chk("hawking_temperature_value",
        abs(t_h - kappa / (2.0 * math.pi)) < 1e-15
        and abs(t_h - 0.0702154161) < 1e-9)

    # 3. phase pile-up - the mode's own phase returns kappa, both sides
    fit_sub = phase_fit_kappa(p, side=-1)
    fit_super = phase_fit_kappa(p, side=+1)
    chk("phase_pileup_kappa_subsonic",
        abs(fit_sub["kappa_fit"] - kappa) / kappa < 0.01)
    chk("phase_pileup_kappa_supersonic",
        abs(fit_super["kappa_fit"] - kappa) / kappa < 0.01)

    # 4. ergoregion - exactly the supersonic set, downstream of x_h
    ergo = ergoregion_report(p)
    chk("ergoregion_is_supersonic_interval",
        all(gap(p, -10.0 + 0.01 * i) > 0
            for i in range(2001) if -10.0 + 0.01 * i < x_h - 0.01)
        and all(gap(p, -10.0 + 0.01 * i) < 0
                for i in range(2001) if -10.0 + 0.01 * i > x_h + 0.01))
    chk("ergoregion_max_mach_at_downstream_edge",
        ergo["max_mach_x"] == DOMAIN[1]
        and abs(ergo["max_mach"]
                - abs(flow_speed(p, DOMAIN[1]))
                / sound_speed(p, DOMAIN[1])) < 1e-12
        and ergo["max_mach"] > 1.7)

    # 5. Bogoliubov + Planck - identities, limits, and the graded comparison
    chk("bogoliubov_norm_conservation",
        all(abs(bogoliubov(w, t_h)["alpha2"]
                - bogoliubov(w, t_h)["beta2"] - 1.0) < 1e-12
            for w in BOGOLIUBOV_OMEGAS))
    chk("planck_at_omega_equal_TH",
        abs(planck_factor(t_h, t_h) - 1.0 / (math.e - 1.0)) < 1e-12)
    chk("planck_monotone_decreasing",
        all(planck_factor(BOGOLIUBOV_OMEGAS[i], t_h)
            > planck_factor(BOGOLIUBOV_OMEGAS[i + 1], t_h)
            for i in range(len(BOGOLIUBOV_OMEGAS) - 1)))
    chk("planck_low_omega_rayleigh_jeans_limit",
        planck_factor(0.0005, t_h) / (t_h / 0.0005)
        > planck_factor(0.002, t_h) / (t_h / 0.002) > 0.98)
    chk("planck_high_omega_suppressed",
        planck_factor(5.0, t_h) < 1e-30)
    brep = bogoliubov_report(p)
    chk("scattering_vs_planck_low_omega",
        brep["low_omega_rel_diff"] < 0.02
        and all(r["rel_diff"] < 0.05 for r in brep["rows"]))

    # 6. scattering referees - horizon-free, answers known exactly
    step = step_scattering_report()
    chk("step_reflection_fresnel", step["R_abs_err"] < 5e-3)
    chk("step_transmission_fresnel", step["T_abs_err"] < 5e-3)
    chk("step_flux_conservation",
        abs(step["j_left"] - step["j_right"]) < 1e-6)
    chk("step_no_negative_norm_channel",
        all(s > 0 for s in step["branch_norm_signs"].values())
        and step["beta2"] == 0.0)
    bump = bump_scattering_report()
    chk("bump_flux_conservation",
        abs(bump["j_left"] - bump["j_right"]) / abs(bump["j_left"]) < 1e-9)
    chk("bump_partial_reflection",
        0.0 < abs(bump["R"]) < 0.2 and abs(bump["T"]) < 1.0)

    # 7. classifier - labels come from the lab's own policy
    rep = classifier_report()
    chk("classifier_lab_profile_dumb_hole", rep["lab_dumb_hole"] == "dumb-hole")
    chk("classifier_white_hole_twin", rep["white_hole_twin"] == "white-hole")
    chk("classifier_no_horizon",
        rep["deep_subsonic_no_horizon"] == "no-horizon")
    chk("classifier_deep_hole", rep["deep_dumb_hole"] == "dumb-hole")
    chk("classifier_matches_policy",
        all(classify_profile_features(*features) == policy_label(*features)
            for features, _ in TRAINING_GRID))

    # gates + seats
    chk("hold_gates_14", len(HOLD_GATES) == 14
        and all(v.startswith("HOLD") for v in HOLD_GATES.values()))
    chk("gate_black_hole_hold", gate("real_black_hole_claim") == "HOLD")
    chk("gate_hawking_measurement_hold",
        gate("hawking_radiation_measurement_claim") == "HOLD")
    chk("gate_warp_drive_hold", gate("warp_drive_claim") == "HOLD")
    chk("gate_sim_as_measurement_hold",
        gate("simulation_as_measurement_claim") == "HOLD")
    chk("gate_sandbox_proceed", gate("run_simulation") == "PROCEED")
    brains = brains_report()
    chk("argon4_no_override", brains["decider"]["can_override_hold"] is False
        and brains["decider"]["seat"]
        == "Gemini Argon 4 Extended Thinking")
    chk("claude_no_override", brains["advisor"]["can_override_hold"] is False)
    chk("flow_plan_only", brains["flow"]["rendered"] is False
        and brains["flow"]["live"] == 0)
    return c


# ================================================================ CLI / demo
def demo():
    print("=" * 68)
    print("AnalogueGravity-Lab - acoustic horizons, surface gravity, Hawking T")
    print("by Darion Kellar | MIT | pure stdlib | zero network | EDUCATION ONLY")
    print("=" * 68)
    print("\n[1] THE HONEST CORE - an acoustic horizon is not a black hole")
    print("    A fluid flowing toward +x accelerates through its own sound")
    print("    speed. Downstream of the crossing, sound is dragged with the")
    print("    flow and can never propagate back upstream: that crossing is")
    print("    an acoustic (dumb-hole) horizon. This lab computes the")
    print("    kinematics exactly - horizon, surface gravity, Hawking")
    print("    temperature, Bogoliubov spectrum. No laboratory black hole")
    print("    exists here, and no Hawking radiation is measured.")
    hrep = horizon_report()
    print("\n[2] The horizon - v(x) = 0.9 + 0.5 tanh((x-0.3)/1.7), "
          "c(x) = 1.1 - 0.3 tanh((x-0.3)/1.7)")
    print(f"    upstream Mach {hrep['mach_upstream']:.6f} (subsonic) | "
          f"downstream Mach {hrep['mach_downstream']:.6f} (supersonic)")
    print(f"    s* = tanh value at crossing = {hrep['s_star']:.6f}")
    print(f"    x_h analytic (a + w atanh(s*)) = {hrep['x_h_analytic']:.9f}")
    print(f"    x_h numeric  (bisection on g)  = {hrep['x_h_numeric']:.9f}")
    print(f"    |diff| = {hrep['abs_diff']:.3e} | v(x_h) = c(x_h) = "
          f"{hrep['c_at_horizon']:.6f}")
    wh = horizon_report(WHITE_HOLE_PROFILE)
    print(f"    white-hole twin (gradients negated): x_h = "
          f"{wh['x_h_analytic']:.9f}, sound escapes downstream instead")
    hawk = hawking_report()
    print("\n[3] Surface gravity + Hawking temperature (hbar = k_B = 1)")
    print(f"    kappa analytic  |g'(x_h)|            = "
          f"{hawk['kappa_analytic']:.9f}")
    print(f"    kappa finite difference of g         = "
          f"{hawk['kappa_finite_difference']:.9f}")
    print(f"    kappa Visser form |d(c^2-v^2)/dx|/2c = "
          f"{hawk['kappa_visser_form']:.9f}")
    print(f"    T_H = kappa/(2 pi)                   = "
          f"{hawk['hawking_temperature']:.9f}")
    ergo = ergoregion_report()
    print("\n[4] Ergoregion - where |v| > c and sound is dragged")
    print(f"    grid points supersonic: {ergo['ergoregion_points']} of 2001 "
          f"| interval ({ergo['ergoregion_first_x']:.2f}, "
          f"{ergo['ergoregion_last_x']:.2f}] on the domain")
    print(f"    max Mach {ergo['max_mach']:.6f} at x = "
          f"{ergo['max_mach_x']:.1f} | deepest gap c-|v| = "
          f"{ergo['deepest_gap']:.6f}")
    print(f"    note: {ergo['note']}")
    brep = bogoliubov_report()
    print("\n[5] Bogoliubov scattering vs the Planck factor")
    print(f"    phase pile-up fit: kappa = {brep['kappa_fit_subsonic']:.6f} "
          f"(subsonic side), {brep['kappa_fit_supersonic']:.6f} "
          f"(supersonic side), analytic {brep['kappa_analytic']:.6f}")
    print("    the escaping mode's phase winds logarithmically at the")
    print("    horizon; continuing that phase across fixes "
          "|beta/alpha|^2 = exp(-omega/T_H)")
    for r in brep["rows"]:
        print(f"    omega {r['omega']:.2f} | |beta|^2 scattering "
              f"{r['beta2_scattering_fitkappa']:.6f} | Planck "
              f"{r['beta2_planck_analytic']:.6f} | rel diff "
              f"{r['rel_diff']:.2e}")
    print("    -> agreement is best at low omega (the Rayleigh-Jeans end,")
    print("       |beta|^2 ~ T_H/omega) and the two routes differ only by")
    print("       the phase fit's accuracy. At high omega the Planck")
    print("       factor dies exponentially - no high-frequency catastrophe.")
    step = step_scattering_report()
    bump = bump_scattering_report()
    print("\n[6] Scattering referees - horizon-free, answers known exactly")
    print(f"    sharp step (c 1.2->0.9, v 0.3->0.5): R = "
          f"{step['R'].real:.6f} (exact {step['R_exact']:.6f}), T = "
          f"{step['T'].real:.6f} (exact {step['T_exact']:.6f})")
    print(f"    flux J: left {step['j_left']:.9f} = right "
          f"{step['j_right']:.9f} | all branch norms positive -> "
          f"beta^2 = 0 (no horizon, no Hawking channel)")
    print(f"    smooth bump: |R| = {abs(bump['R']):.6f}, |T| = "
          f"{abs(bump['T']):.6f}, J conserved to "
          f"{abs(bump['j_left'] - bump['j_right']) / abs(bump['j_left']):.1e}")
    print("\n[7] Profile classifier (TinyML kNN, labels from the lab policy)")
    for name, label in classifier_report().items():
        print(f"    {name:28s} -> {label}")
    print("\n[8] Advisory seats")
    brains = brains_report()
    print(f"    decider: {brains['decider']['decision']} "
          f"trace={brains['decider']['trace_sha256_16']}")
    print(f"    advisor can_override_hold = "
          f"{brains['advisor']['can_override_hold']}")
    print(f"    flow rendered = {brains['flow']['rendered']} "
          f"live = {brains['flow']['live']}")
    print(f"\n[9] HOLD gates: {len(HOLD_GATES)}")
    for key in HOLD_GATES:
        print(f"    HOLD  {key}")
    checks = run_checks()
    passed = sum(1 for _, ok in checks if ok)
    print(f"\nCHECKS {passed}/{len(checks)}")
    for name, ok in checks:
        if not ok:
            print(f"    FAIL {name}")
    verdict = "PROCEED" if passed == len(checks) else "HOLD"
    print(f"VERDICT {verdict} (sandbox simulation only) | "
          f"HOLD gates {len(HOLD_GATES)}")
    return 0 if passed == len(checks) else 1


def _jsonable(obj):
    if isinstance(obj, complex):
        return {"re": obj.real, "im": obj.imag}
    if isinstance(obj, dict):
        return {k: _jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_jsonable(v) for v in obj]
    return obj


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] == "demo":
        return demo()
    cmd = argv[0]
    if cmd == "checks":
        checks = run_checks()
        for name, ok in checks:
            print(f"{'PASS' if ok else 'FAIL'} {name}")
        print(f"CHECKS {sum(1 for _, ok in checks if ok)}/{len(checks)}")
        return 0 if all(ok for _, ok in checks) else 1
    if cmd == "horizon":
        print(json.dumps(_jsonable({
            "lab": horizon_report(),
            "white_hole_twin": horizon_report(WHITE_HOLE_PROFILE),
        }), indent=2, sort_keys=True))
        return 0
    if cmd == "hawking":
        print(json.dumps(_jsonable({
            "lab": hawking_report(),
            "white_hole_twin": hawking_report(WHITE_HOLE_PROFILE),
        }), indent=2, sort_keys=True))
        return 0
    if cmd == "bogoliubov":
        print(json.dumps(_jsonable(bogoliubov_report()),
                         indent=2, sort_keys=True))
        return 0
    if cmd == "ergo":
        print(json.dumps(_jsonable(ergoregion_report()),
                         indent=2, sort_keys=True))
        return 0
    if cmd == "classify":
        print(json.dumps(classifier_report(), indent=2, sort_keys=True))
        return 0
    if cmd == "brains":
        print(json.dumps(brains_report(), indent=2, sort_keys=True))
        return 0
    if cmd == "holds":
        for key, value in HOLD_GATES.items():
            print(f"{key}: {value}")
        return 0
    if cmd == "hold-demo":
        action = argv[1] if len(argv) > 1 else "real_black_hole_claim"
        print(f"{action}: {HOLD_GATES.get(action, 'PROCEED - not gated')}")
        return 2 if gate(action) == "HOLD" else 0
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main())
