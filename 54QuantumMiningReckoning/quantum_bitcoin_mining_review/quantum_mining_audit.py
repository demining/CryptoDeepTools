import argparse
import csv
import json
import math
from pathlib import Path


def audit(destination):
    destination.mkdir(parents=True, exist_ok=True)
    t_iter = 8000 / 51000
    t = 600.0
    v = 1 / t_iter
    k = math.floor(t / t_iter)
    q = 1.04e6
    power = q * 12 / 0.18
    eh = 17.5 / 1e12
    target = 0.5
    rows = []
    for b in (32, 64, 78.6, 79, 96, 160, 256):
        p = 2.0 ** (-b)
        angle = (2*k + 1) * math.asin(math.sqrt(p))
        p1 = math.sin(angle)**2
        logL = math.log10(-math.log1p(-target)) - math.log10(-math.log1p(-p1))
        classical = eh * math.log1p(-target) / math.log1p(-p) / t
        log_power = logL + math.log10(power)
        rows.append(dict(b=b, k=k, angle=angle, p1=p1, log10_L=logL,
                         log10_Q=logL+math.log10(q), log10_W=log_power,
                         gamma_exact=10**(log_power-math.log10(classical)),
                         relative_small_angle_error=abs(4*v*v*t*t*p/p1-1)))
    with (destination/'audit.csv').open('w', newline='') as f:
        writer=csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    lo, hi = 0.1, 3.0
    for _ in range(100):
        x = (lo+hi)/2
        if x - 2*(-math.expm1(-x)) > 0: hi=x
        else: lo=x
    summary = dict(k=k, v=v, machine_W=power,
        gamma_small_angle=power/(4*eh*v*v*t),
        T_iteration=2*304128+2048+8*(256-2),
        appendix_B_W=(1e6*1.602176634e-19)**2/(5*6.62607015e-34),
        expected_nonce_solutions=2**(32-78.6),
        classical_D1_W=eh*2**32/600,
        peaceful_optimum_s=600*(lo+hi)/2,
        fleet_multiplier_99_vs_50=math.log(100)/math.log(2))
    assert summary['T_iteration']==612336
    assert 956 < summary['peaceful_optimum_s'] < 957
    (destination/'summary.json').write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
    return summary


def toy(destination):
    import cirq
    import numpy as np
    q = cirq.LineQubit.range(4)
    marked = 11
    bits = [(marked >> (3-i)) & 1 for i in range(4)]
    circuit=cirq.Circuit(cirq.H.on_each(*q))
    def phase_flip(bit_pattern):
        zeros=[qubit for qubit, bit in zip(q, bit_pattern) if not bit]
        return [cirq.X.on_each(*zeros), cirq.Z(q[-1]).controlled_by(*q[:-1]),
                cirq.X.on_each(*zeros)]
    for _ in range(3):
        circuit.append(phase_flip(bits))
        circuit.append(cirq.H.on_each(*q))
        circuit.append(phase_flip([0]*4))
        circuit.append(cirq.H.on_each(*q))
    simulator=cirq.Simulator(dtype=np.complex128, seed=12345)
    state=simulator.simulate(circuit, qubit_order=q).final_state_vector
    observed=float(abs(state[marked])**2)
    expected=math.sin(7*math.asin(1/4))**2
    assert abs(observed-expected)<1e-10, (observed, expected)
    circuit.append(cirq.measure(*q, key='result'))
    histogram=dict(simulator.run(circuit, repetitions=1000).histogram(key='result'))
    result=dict(marked_state='1011', iterations=3, exact_probability=expected,
                simulated_probability=observed,
                counts={str(key):int(value) for key,value in histogram.items()},
                cirq_version=cirq.__version__)
    (destination/'toy.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--toy', action='store_true')
    parser.add_argument('--out', type=Path, default=Path('results'))
    args=parser.parse_args()
    audit(args.out)
    if args.toy: toy(args.out)
