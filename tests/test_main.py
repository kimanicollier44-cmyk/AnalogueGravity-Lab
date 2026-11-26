"""Tests for AnalogueGravity-Lab. Every test grades a computed number
against a closed form or an independent implementation in main.py."""
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import main as ag

TOL = 1e-9


def test_profile_asymptotes():
    p = ag.LAB_PROFILE
    assert ag.flow_speed(p, -10.0) < ag.sound_speed(p, -10.0)
    assert ag.flow_speed(p, 10.0) > ag.sound_speed(p, 10.0)
    assert ag.sound_speed(p, 10.0) > 0


def test_horizon_numeric_matches_analytic():
    rep = ag.horizon_report()
    assert rep["kind"] == "dumb-hole"
    assert abs(rep["x_h_analytic"]
               - (ag.A + ag.W * math.atanh(0.25))) < 1e-12
    assert rep["abs_diff"] < TOL
    assert abs(rep["v_at_horizon"] - rep["c_at_horizon"]) < 1e-12
    assert abs(rep["c_at_horizon"] - 1.025) < 1e-12


def test_white_hole_twin():
    rep = ag.horizon_report(ag.WHITE_HOLE_PROFILE)
    assert rep["kind"] == "white-hole"
    assert abs(rep["x_h_analytic"]
               - (ag.A - ag.W * math.atanh(0.25))) < 1e-12
    assert rep["abs_diff"] < TOL


def test_kappa_three_routes_agree():
    p = ag.LAB_PROFILE
    x_h = ag.horizon_analytic(p)
    kappa = ag.surface_gravity_analytic(p)
    assert abs(kappa - (0.8 / 1.7) * (1 - 0.25 ** 2)) < 1e-15
    assert abs(ag.surface_gravity_fd(p, x_h) - kappa) / kappa < 1e-8
    assert abs(ag.surface_gravity_visser(p, x_h) - kappa) / kappa < 1e-8


def test_kappa_scales_inverse_width():
    wide = ag.make_profile(w=2.0 * ag.W)
    ratio = (ag.surface_gravity_fd(ag.LAB_PROFILE,
                                   ag.horizon_analytic(ag.LAB_PROFILE))
             / ag.surface_gravity_fd(wide, ag.horizon_analytic(wide)))
    assert abs(ratio - 2.0) < 1e-4


def test_hawking_temperature():
    t_h = ag.hawking_temperature()
    assert abs(t_h - ag.surface_gravity_analytic(ag.LAB_PROFILE)
               / (2 * math.pi)) < 1e-15
    assert abs(t_h - 0.0702154161) < TOL


def test_phase_pileup_returns_kappa():
    kappa = ag.surface_gravity_analytic(ag.LAB_PROFILE)
    for side in (-1, +1):
        fit = ag.phase_fit_kappa(side=side)
        assert abs(fit["kappa_fit"] - kappa) / kappa < 0.01


def test_ergoregion_is_supersonic_interval():
    p = ag.LAB_PROFILE
    x_h = ag.horizon_analytic(p)
    for i in range(2001):
        x = -10.0 + 0.01 * i
        if x < x_h - 0.01:
            assert ag.gap(p, x) > 0
        elif x > x_h + 0.01:
            assert ag.gap(p, x) < 0
    ergo = ag.ergoregion_report()
    assert ergo["ergoregion_points"] == 927
    assert ergo["max_mach"] > 1.7


def test_bogoliubov_norm_conservation():
    t_h = ag.hawking_temperature()
    for w in ag.BOGOLIUBOV_OMEGAS:
        b = ag.bogoliubov(w, t_h)
        assert abs(b["alpha2"] - b["beta2"] - 1.0) < 1e-12
        assert abs(b["beta2"] - ag.planck_factor(w, t_h)) < 1e-12


def test_planck_limits():
    t_h = ag.hawking_temperature()
    assert abs(ag.planck_factor(t_h, t_h) - 1.0 / (math.e - 1.0)) < 1e-12
    assert ag.planck_factor(5.0, t_h) < 1e-30
    rj_small = ag.planck_factor(0.0005, t_h) / (t_h / 0.0005)
    rj_big = ag.planck_factor(0.002, t_h) / (t_h / 0.002)
    assert rj_small > rj_big > 0.98


def test_scattering_vs_planck_low_omega():
    rep = ag.bogoliubov_report()
    assert rep["low_omega_rel_diff"] < 0.02
    diffs = [r["rel_diff"] for r in rep["rows"]]
    assert diffs[0] < diffs[-1]  # best at low omega, as advertised


def test_step_scattering_fresnel():
    step = ag.step_scattering_report()
    assert abs(step["R_exact"] - (-1.0 / 7.0)) < 1e-15
    assert abs(step["T_exact"] - (6.0 / 7.0)) < 1e-15
    assert step["R_abs_err"] < 5e-3
    assert step["T_abs_err"] < 5e-3
    assert abs(step["j_left"] - step["j_right"]) < 1e-6
    assert all(s > 0 for s in step["branch_norm_signs"].values())
    assert step["beta2"] == 0.0


def test_bump_scattering_flux():
    bump = ag.bump_scattering_report()
    assert (abs(bump["j_left"] - bump["j_right"])
            / abs(bump["j_left"])) < 1e-9
    assert 0.0 < abs(bump["R"]) < 0.2
    assert abs(bump["T"]) < 1.0


def test_classifier_scenarios():
    rep = ag.classifier_report()
    assert rep["lab_dumb_hole"] == "dumb-hole"
    assert rep["white_hole_twin"] == "white-hole"
    assert rep["deep_subsonic_no_horizon"] == "no-horizon"
    assert rep["deep_dumb_hole"] == "dumb-hole"


def test_classifier_matches_policy_on_grid():
    for features, _ in ag.TRAINING_GRID:
        assert (ag.classify_profile_features(*features)
                == ag.policy_label(*features))


def test_hold_gates():
    assert len(ag.HOLD_GATES) == 14
    assert ag.gate("real_black_hole_claim") == "HOLD"
    assert ag.gate("hawking_radiation_measurement_claim") == "HOLD"
    assert ag.gate("warp_drive_claim") == "HOLD"
    assert ag.gate("run_simulation") == "PROCEED"


def test_seats_cannot_override():
    brains = ag.brains_report()
    assert brains["decider"]["can_override_hold"] is False
    assert brains["advisor"]["can_override_hold"] is False
    assert brains["flow"]["rendered"] is False
    assert brains["flow"]["live"] == 0


def test_run_checks_all_pass():
    checks = ag.run_checks()
    assert all(ok for _, ok in checks), [n for n, ok in checks if not ok]


def test_hold_demo_exits_2():
    root = Path(__file__).resolve().parent.parent
    proc = subprocess.run([sys.executable, str(root / "main.py"), "hold-demo"],
                          capture_output=True, text=True)
    assert proc.returncode == 2
    assert "HOLD" in proc.stdout


def test_demo_deterministic():
    root = Path(__file__).resolve().parent.parent
    a = subprocess.run([sys.executable, str(root / "main.py"), "demo"],
                       capture_output=True, text=True)
    b = subprocess.run([sys.executable, str(root / "main.py"), "demo"],
                       capture_output=True, text=True)
    assert a.returncode == 0 and b.returncode == 0
    assert a.stdout == b.stdout


def test_cli_json_subcommands():
    import json
    for cmd, key in (("horizon", "lab"), ("hawking", "lab"),
                     ("bogoliubov", "rows"), ("ergo", "ergoregion_points"),
                     ("classify", "lab_dumb_hole")):
        proc = subprocess.run(
            [sys.executable,
             str(Path(__file__).resolve().parent.parent / "main.py"), cmd],
            capture_output=True, text=True)
        assert proc.returncode == 0
        assert key in json.loads(proc.stdout)
