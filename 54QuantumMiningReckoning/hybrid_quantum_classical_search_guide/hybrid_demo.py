import argparse, csv, json, math
from pathlib import Path
import numpy as np
from scipy.stats import binom
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

p = argparse.ArgumentParser()
p.add_argument("--domain", type=int, default=256)
p.add_argument("--eta", type=float, default=1/256)
p.add_argument("--classical", type=int, default=4)
p.add_argument("--max-quantum", type=int, default=20)
p.add_argument("--out", default="results")
p.add_argument("--smoke", action="store_true")
a = p.parse_args()
if not (0 <= a.classical < a.domain and 0 <= a.eta <= 1 and a.max_quantum >= 0):
    p.error("Require 0 <= classical < domain, eta in [0,1], max-quantum >= 0")
d = Path(a.out); d.mkdir(parents=True, exist_ok=True)
L = a.domain - a.classical
k = np.arange(L+1)
weights = binom.pmf(k, L, a.eta)
theta = np.arcsin(np.sqrt(k/L))
fail = (1-a.eta)**a.classical
rows = []
for q in range(a.max_quantum+1):
    success = 1-fail + fail*float(weights @ np.sin((2*q+1)*theta)**2)
    raw = a.eta*(2*math.sqrt(a.classical)+2*q+1)**2
    cap = min(1.0, raw, 1-(1-a.eta)**a.domain)
    rows.append(dict(quantum_queries=q, hybrid_success=success,
                     raw_bound=raw, capped_bound=cap,
                     classical_only=1-(1-a.eta)**(a.classical+1)))
assert all(r['hybrid_success'] <= r['capped_bound']+1e-11 for r in rows)
with (d/'hybrid_search.csv').open('w', newline='') as f:
    w=csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
plt.plot([r['quantum_queries'] for r in rows], [r['hybrid_success'] for r in rows], 'o-', label='Fixed-iteration hybrid algorithm')
plt.plot([r['quantum_queries'] for r in rows], [r['capped_bound'] for r in rows], '--', label='Upper bound + existence cap')
plt.axhline(rows[0]['classical_only'], color='gray', linestyle=':', label='Classical + final guess')
plt.xlabel('Quantum phase-oracle queries'); plt.ylabel('Unconditional success probability')
plt.ylim(0,1); plt.legend(); plt.tight_layout(); plt.savefig(d/'hybrid_search.png', dpi=160)
report={'parameters':vars(a), 'all_points_below_bound':True,
        'q0_success':rows[0]['hybrid_success'],
        'best_tested_row':max(rows,key=lambda r:r['hybrid_success']),
        'method':'Exact binomial average, floating-point evaluation; no Monte Carlo'}
if a.smoke:
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector
    from qiskit_algorithms import Grover, AmplificationProblem
    oracle=QuantumCircuit(2); oracle.cz(0,1)
    problem=AmplificationProblem(oracle, is_good_state=['11'])
    circuit=Grover(iterations=1).construct_circuit(problem, power=1, measurement=False)
    prob=float(Statevector.from_instruction(circuit).probabilities_dict().get('11',0))
    assert abs(prob-1) < 1e-10
    report['qiskit_smoke_probability_11']=prob
(d/'summary.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
