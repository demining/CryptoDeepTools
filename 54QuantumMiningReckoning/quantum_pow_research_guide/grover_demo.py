import argparse
import csv
import json
import math
from pathlib import Path
from importlib.metadata import version
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

parser = argparse.ArgumentParser()
parser.add_argument("--qubits", type=int, default=4)
parser.add_argument("--shots", type=int, default=8192)
args = parser.parse_args()
if not 2 <= args.qubits <= 8 or args.shots < 1:
    parser.error("Use 2..8 qubits and a positive shot count")
n = args.qubits
marked = 5 % (2**n)

def phase_zero(qc):
    qc.h(n - 1)
    qc.mcx(list(range(n - 1)), n - 1)
    qc.h(n - 1)

def oracle(qc):
    zeros = [i for i in range(n) if not ((marked >> i) & 1)]
    for i in zeros:
        qc.x(i)
    phase_zero(qc)
    for i in zeros:
        qc.x(i)

def diffuser(qc):
    qc.h(range(n))
    qc.x(range(n))
    phase_zero(qc)
    qc.x(range(n))
    qc.h(range(n))

out = Path("results")
out.mkdir(exist_ok=True)
rows = []
counts_log = {}
for noise_strength in [0.0, 0.001, 0.01]:
    noise = NoiseModel()
    noise.add_all_qubit_quantum_error(depolarizing_error(noise_strength, 1), ["u"])
    noise.add_all_qubit_quantum_error(depolarizing_error(noise_strength, 2), ["cx"])
    sim = AerSimulator(method="density_matrix", noise_model=noise)
    for iterations in range(7):
        qc = QuantumCircuit(n)
        qc.h(range(n))
        for _ in range(iterations):
            oracle(qc)
            diffuser(qc)
        qc.measure_all()
        compiled = transpile(qc, sim, basis_gates=["u", "cx"], optimization_level=0, seed_transpiler=17)
        counts = sim.run(compiled, shots=args.shots, seed_simulator=17).result().get_counts()
        key = format(marked, f"0{n}b")
        successes = counts.get(key, 0)
        p = successes / args.shots
        z = 1.96
        denom = 1 + z*z/args.shots
        center = (p + z*z/(2*args.shots))/denom
        half = z*math.sqrt(p*(1-p)/args.shots + z*z/(4*args.shots**2))/denom
        ideal = math.sin((2*iterations+1)*math.asin(1/math.sqrt(2**n)))**2
        rows.append(dict(qubits=n, marked=key, noise=noise_strength, iterations=iterations,
                         ideal_probability=ideal, observed_probability=p,
                         wilson95_low=center-half, wilson95_high=center+half,
                         transpiled_depth=compiled.depth(),
                         cx_count=compiled.count_ops().get("cx", 0), shots=args.shots))
        counts_log[f"{noise_strength}:{iterations}"] = dict(counts)
with (out/"grover.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
(out/"counts.json").write_text(json.dumps(counts_log, indent=2))
(out/"versions.json").write_text(json.dumps({k: version(k) for k in ["qiskit", "qiskit-aer"]}, indent=2))
for row in rows:
    print(row)
print("Toy marked-state oracle only: no SHA-256 circuit, Bitcoin mining, or hardware energy measurement.")
