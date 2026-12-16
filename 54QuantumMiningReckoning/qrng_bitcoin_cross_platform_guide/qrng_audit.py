#!/usr/bin/env python3
"""Independent analytical audit; not the authors' scheduler or a physical QRNG."""
import argparse, csv, json, math
from pathlib import Path

def probability(p, u):
    return -math.expm1(u * math.log1p(-p))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='results')
    args = ap.parse_args()
    dest = Path(args.out); dest.mkdir(parents=True, exist_ok=True)
    rows = []
    for p in (0.001, 1e-9):
        baseline = probability(p, 1000)
        for u in (750, 800, 850, 900, 950, 962, 1000):
            value = probability(p, u)
            rows.append(dict(p=p, k=1000, U=u, eta=u/1000,
                             probability=value, normalized=value/baseline,
                             linear=u*p))
    with (dest/'probability.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    overlap = len(set(range(1000)) | set(range(500,1500))) / 2000
    workers = 64
    before = ['A'] * workers; after = ['B'] * workers
    rho = sum(x != y for x,y in zip(before, after)) / workers
    diversity = len(set(after)) / workers
    tests = dict(overlap_label_eta=1.0, overlap_header_eta=overlap,
                 common_refresh_rho=rho, common_refresh_D=diversity,
                 common_refresh_header_eta=1/workers,
                 mean_entropy_bits_per_second=workers*256/60,
                 startup_entropy_bits=workers*256,
                 scope='Toy set coverage; not Bitcoin hashing, QRNG certification, or original simulation')
    assert overlap == 0.75 and rho == 1 and diversity == 1/64
    p1 = probability(.001,1000)
    tests['binomial_95_halfwidth_approx'] = 1.96*math.sqrt(p1*(1-p1)/30000)
    tests['normalized_95_halfwidth_exact_baseline'] = tests['binomial_95_halfwidth_approx']/p1
    (dest/'metrics.json').write_text(json.dumps(tests, indent=2)+'\n')
    for row in rows:
        print(f"p={row['p']:g} U={row['U']:4d} P={row['probability']:.12f} normalized={row['normalized']:.12f}")
    print(json.dumps(tests, indent=2))
if __name__ == '__main__':
    main()
