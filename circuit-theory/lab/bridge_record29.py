"""Recompute the seed-41 bridge, record 29, from five archived relative readings.
Tính lại bản ghi 29 từ năm số đọc lưu trữ bằng phương trình nút (Python 3.10+).

Source / Nguồn: Kim Duc Tran & Kim Phuc Tran, resistive-network-certificates
https://github.com/kimphuctran/resistive-network-certificates/tree/0a9f125b464c482d879dbe46edd3a04b1e685c7c
Input values: docs/engine.js. Regression values: results/shunt.csv, port 3.
No downloads. The script uses physical conductance loss and direct nodal solves.
"""

from functools import lru_cache

EDGES = ((0, 1), (0, 2), (1, 3), (2, 3), (1, 2))
SERVICE = (0, 3)
NOMINAL = (1.1816604411848017, 1.1071728362542397, 0.8503882987152809,
           1.130795234372298, 1.1396288293724781)
OBSERVED = (0.004701808358628851, 0.000906448407622871, 0.07614673166844531,
            0.11102725596393759, 0.013823462233741993)
GOOD_RADIUS = 0.003
MAX_LOSS = 0.65
LOW = 0.015
HIGH = 0.025


@lru_cache(maxsize=16384)
def resistance(fault, loss, port, shunt=0.0):
    """Apply 1 A between port nodes. Ground node 3. Return ΔV/1 A in ohms."""
    # Ma trận dẫn nút rút gọn; cột cuối là dòng kích thích.
    matrix = [[0.0] * 4 for _ in range(3)]
    for edge_id, (a, b) in enumerate(EDGES):
        g = NOMINAL[edge_id] * (1.0 - loss if edge_id == fault else 1.0)
        if edge_id == 2:
            g += shunt
        if a != 3:
            matrix[a][a] += g
        if b != 3:
            matrix[b][b] += g
        if a != 3 and b != 3:
            matrix[a][b] -= g
            matrix[b][a] -= g
    for node, current in zip(port, (1.0, -1.0)):
        if node != 3:
            matrix[node][3] += current
    # Positive definite grounded matrix, so all elimination pivots are positive.
    for j in range(3):
        pivot = matrix[j][j]
        matrix[j] = [entry / pivot for entry in matrix[j]]
        for k in range(3):
            if k != j:
                factor = matrix[k][j]
                matrix[k] = [x - factor * y for x, y in zip(matrix[k], matrix[j])]
    voltage = [row[3] for row in matrix] + [0.0]
    return voltage[port[0]] - voltage[port[1]]


def change(fault, loss, port, shunt=0.0):
    return resistance(fault, loss, port, shunt) / resistance(0, 0.0, port) - 1.0


def crossing(f, xlo, xhi, target):
    """Bisection of a continuous, increasing response over a bracketed interval."""
    for _ in range(55):
        xmid = (xlo + xhi) / 2.0
        if f(xmid) < target:
            xlo = xmid
        else:
            xhi = xmid
    return (xlo + xhi) / 2.0


def good_interval(fault, probe):
    # Probe Pj measures its edge-port resistance. Đầu dò Pj đo điện trở tương đương tại hai đầu của nhánh j.
    response = lambda loss: change(fault, loss, EDGES[probe])
    ymin, ymax = response(0.0), response(MAX_LOSS)
    lower, upper = OBSERVED[probe] - GOOD_RADIUS, OBSERVED[probe] + GOOD_RADIUS
    if ymax < lower or ymin > upper:
        return None
    lo = 0.0 if lower <= ymin else crossing(response, 0.0, MAX_LOSS, lower)
    hi = MAX_LOSS if upper >= ymax else crossing(response, 0.0, MAX_LOSS, upper)
    return lo, hi


def compatible(probes):
    """Return all nonempty intersections allowing up to one arbitrary reading."""
    pieces = []
    for fault in range(5):
        allowed = {probe: good_interval(fault, probe) for probe in probes}
        for omitted in (None, *probes):
            intervals = [bounds for probe, bounds in allowed.items() if probe != omitted]
            if any(bounds is None for bounds in intervals):
                continue
            lo = max([0.0] + [bounds[0] for bounds in intervals])
            hi = min([MAX_LOSS] + [bounds[1] for bounds in intervals])
            if lo <= hi:
                pieces.append((fault, lo, hi))
    return pieces


def solve(probe_numbers):
    pieces = compatible(tuple(number - 1 for number in probe_numbers))
    if not pieces:
        raise ValueError("No compatible state / Không có trạng thái phù hợp")
    # Effective resistance is monotone in branch loss, even with a fixed shunt.
    pre_min = min(change(f, lo, SERVICE) for f, lo, _ in pieces)
    def worst(shunt):
        return max(change(f, hi, SERVICE, shunt) for f, _, hi in pieces)
    # This bracket contains a finite crossing for the three archived designs below.
    if not worst(0.0) > HIGH > worst(1.0):
        raise ValueError("Critical shunt is outside the teaching example bracket")
    threshold = crossing(lambda shunt: -worst(shunt), 0.0, 1.0, -HIGH)
    pre_max = worst(0.0)
    action = "accept" if pre_max < HIGH else "inspect" if pre_min > LOW else "defer"
    return sorted({f + 1 for f, _, _ in pieces}), action, pre_min, pre_max, worst(0.100), threshold


def main():
    # Archived fractions / Tỷ lệ trong bảng gốc, before multiplying by 100.
    archived = {
        (1, 3, 4): (0.08414337017326567, 0.04956363334959568, 0.18004822333703072),
        (3, 4, 5): (0.04876073257458513, 0.017197351994647336, 0.07402948530723671),
        (1, 2, 3, 4, 5): (0.04876073257458513, 0.017197351994647336, 0.07402948530723671),
    }
    print("Record 29 / Bản ghi 29  |  shunt across R3 / nhánh song song R3 = 100 mS")
    print("probes   faults  action    pre_min%   pre_max%   post_max%   critical_mS")
    for probes, reference in archived.items():
        faults, action, pre_min, pre_max, post, threshold = solve(probes)
        calculated = (pre_max, post, threshold)
        if max(abs(x - y) for x, y in zip(calculated, reference)) > 1e-9:
            raise RuntimeError("Archived and calculated results differ")
        print(f"{''.join(map(str, probes)):<8} {','.join(map(str, faults)):<7} "
              f"{action:<9} {100*pre_min:8.4f} {100*pre_max:10.4f} "
              f"{100*post:11.4f} {1000*threshold:13.4f}")


if __name__ == "__main__":
    main()
