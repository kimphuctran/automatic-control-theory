"""Reproduce the 2026 circuit lab. Tái lập bài thực hành mạch điện 2026.

Run / Chạy: python3 rc_diagnosis.py
Optional CSV / Xuất CSV: python3 rc_diagnosis.py --csv results.csv
"""

import argparse
import csv
import math
import random
from collections import Counter
from dataclasses import dataclass

VS = 3.0
R0 = 1000.0
C0 = 100e-6
DT = 0.005
N_SAMPLES = 121
SEED = 2026
N_REPEATS = 20

# label, R/R0, C/C0, voltage-channel gain
# nhãn, R/R0, C/C0, hệ số khuếch đại của kênh đo áp
CASES = (
    ("nominal", 1.0, 1.0, 1.0),
    ("R high", 1.25, 1.0, 1.0),
    ("C high", 1.0, 1.25, 1.0),
    ("R high, C low", 1.25, 0.80, 1.0),
    ("gain error", 1.0, 1.0, 0.85),
    ("borderline R", 1.10, 1.0, 1.0),
)


@dataclass
class Diagnosis:
    decision: str
    reason: str
    tau_s: float | None = None
    r_ohm: float | None = None
    c_f: float | None = None
    rmse_v: float | None = None


def voltage(t, tau):
    return VS * (-math.expm1(-t / tau))


def simulate(rng, r_factor, c_factor, gain):
    # Independent component variation and sensor noise / Dung sai độc lập và nhiễu đo.
    resistance = R0 * r_factor * rng.uniform(0.99, 1.01)
    capacitance = C0 * c_factor * rng.uniform(0.99, 1.01)
    i0 = VS / resistance + rng.gauss(0.0, 15e-6)
    trace = [
        gain * voltage(i * DT, resistance * capacitance) + rng.gauss(0.0, 0.006)
        for i in range(N_SAMPLES)
    ]
    return trace, i0, resistance, capacitance


def crossing_time(trace):
    # The ideal RC reaches 1-e^-1 of the step at tau.
    # Điện áp tụ đạt (1-e^-1) lần biên độ bước sau một hằng số thời gian.
    target = VS * (1.0 - math.exp(-1.0))
    for k in range(1, len(trace)):
        low, high = trace[k - 1], trace[k]
        if low < target <= high:
            return DT * (k - 1 + (target - low) / (high - low))
    return None


def band(ratio):
    # ±8% normal; deviations of at least 12% get a direction.
    # Trong ±8% là bình thường; từ 12% trở lên ghi rõ chiều lệch.
    if abs(ratio - 1.0) <= 0.08:
        return "nominal"
    if ratio >= 1.12:
        return "high"
    if ratio <= 0.88:
        return "low"
    return "review"


def diagnose(trace, i0=None):
    tau = crossing_time(trace)
    if tau is None:
        return Diagnosis("review", "missing crossing")
    rmse = math.sqrt(sum((v - voltage(k * DT, tau)) ** 2 for k, v in enumerate(trace)) / len(trace))
    if rmse > 0.020:
        return Diagnosis("review", "voltage residual > 20 mV", tau, rmse_v=rmse)
    if i0 is None or i0 <= 0:
        return Diagnosis("review", "need independent initial current", tau, rmse_v=rmse)
    resistance = VS / i0
    capacitance = tau / resistance
    r_band, c_band = band(resistance / R0), band(capacitance / C0)
    if "review" in (r_band, c_band):
        return Diagnosis("review", "near component threshold", tau, resistance, capacitance, rmse)
    changes = [f"{name} {state}" for name, state in (("R", r_band), ("C", c_band)) if state != "nominal"]
    return Diagnosis(", ".join(changes) or "nominal", "component bands", tau, resistance, capacitance, rmse)


def experiment():
    rng = random.Random(SEED)
    for label, r_factor, c_factor, gain in CASES:
        for unit in range(1, N_REPEATS + 1):
            trace, i0, true_r, true_c = simulate(rng, r_factor, c_factor, gain)
            result = diagnose(trace, i0)
            yield {
                "scenario": label, "unit": unit, "decision": result.decision,
                "reason": result.reason, "i0_A": i0, "tau_s": result.tau_s,
                "R_ohm_est": result.r_ohm, "C_F_est": result.c_f, "rmse_V": result.rmse_v,
                "R_ohm_true": true_r, "C_F_true": true_c,
                "voltage_only_decision": diagnose(trace).decision,
            }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", help="Write full results / Ghi đầy đủ kết quả")
    args = parser.parse_args()
    rows = list(experiment())
    print(f"Seed / Hạt giống: {SEED}; units / số mạch: {len(rows)}")
    for label, *_ in CASES:
        counts = Counter(row["decision"] for row in rows if row["scenario"] == label)
        print(f"{label:14} {dict(counts)}")
    classified = [row for row in rows if row["decision"] != "review"]
    correct = sum(row["scenario"] == row["decision"] for row in classified)
    voltage_only = sum(row["voltage_only_decision"] != "review" for row in rows)
    print(f"Component decisions / Số kết luận linh kiện: {len(classified)}/{len(rows)}")
    print(f"Matches among decisions / Số đúng khi có kết luận: {correct}/{len(classified)}")
    print(f"Voltage-only component decisions / Số kết luận khi chỉ đo áp: {voltage_only}/{len(rows)}")
    example = next(row for row in rows if row["scenario"] == "R high")
    print("R high #1: I0 = {:.4f} mA, tau = {:.2f} ms, R = {:.1f} ohm, C = {:.2f} uF, RMSE = {:.2f} mV".format(
        1000 * example["i0_A"], 1000 * example["tau_s"], example["R_ohm_est"],
        1e6 * example["C_F_est"], 1000 * example["rmse_V"]))
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
