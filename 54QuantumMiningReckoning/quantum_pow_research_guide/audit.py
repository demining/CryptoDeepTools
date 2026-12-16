import csv
import json
import math
from pathlib import Path

out = Path("results")
out.mkdir(exist_ok=True)
seconds = 600
power_w = 3010
hashrate = 140e12
network_hashrate = 201e18
share = hashrate / network_hashrate
annual_j = 126.7 * 1e12 * 3600
blocks_year = 365 * 24 * 3600 / seconds
energy_window = power_w * seconds
p_window = -math.expm1(-share)
report = {
    "asic_energy_per_600s_J": energy_window,
    "paper_502_J_understatement_factor": energy_window / 502,
    "paper_2258_69_J_understatement_factor": energy_window / 2258.69,
    "historical_hashrate_share": share,
    "approx_probability_per_600s": p_window,
    "expected_solo_energy_per_success_J": energy_window / share,
    "126_7_TWh_network_energy_per_block_J": annual_j / blocks_year,
    "paper_network_energy_3_2267_GJ_understatement_factor": annual_j / blocks_year / 3.2267e9,
    "network_energy_allocated_to_140THs_per_600s_J": annual_j / blocks_year * share,
    "nand_erasures_per_hash_from_inputs": 8588 * 0.625,
    "erased_bits_per_600s_from_inputs": 8588 * 0.625 * hashrate * seconds,
    "landauer_J_at_293_15K_from_inputs": 1.380649e-23 * 293.15 * math.log(2) * 8588 * 0.625 * hashrate * seconds,
    "paper_512bit_energy_implied_temperature_K": 1.4336e-18 / (512 * 1.380649e-23 * math.log(2)),
    "paper_one_layer_Table2_break_even_using_2_5e_10": 2258.69 / 2.5e-10,
}
rows = []
for name, minimum in [("NISQ", 1.4336e-18), ("one_layer", 3.7497e-10), ("two_layers", 4.4996e-9)]:
    rows.append({"architecture": name, "quoted_minimum_J": minimum,
                 "quoted_minimum_times_1706_J": minimum * 1706,
                 "paper_baseline_divided_by_prediction": 2258.69 / (minimum * 1706),
                 "paper_baseline_absolute_break_even_multiplier": 2258.69 / minimum})
with (out / "paper_arithmetic.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
(out / "audit.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
print("Arithmetic audit only; no physical energy advantage has been measured.")
