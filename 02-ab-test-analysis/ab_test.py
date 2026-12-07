"""A/B test analysis: purchase conversion for control and treatment groups.
Data is simulated. For real data, replace the generation block with a CSV read."""
import math

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

rng = np.random.default_rng(7)
N = 10_000
P_CONTROL, P_TEST = 0.100, 0.115

control = rng.binomial(1, P_CONTROL, N)
test = rng.binomial(1, P_TEST, N)

# --- Two-proportion z-test ---
p1, p2 = control.mean(), test.mean()
p_pool = (control.sum() + test.sum()) / (2 * N)
se = math.sqrt(p_pool * (1 - p_pool) * (2 / N))
z = (p2 - p1) / se
p_value = 2 * (1 - stats.norm.cdf(abs(z)))

# --- Confidence interval for the difference ---
se_diff = math.sqrt(p1 * (1 - p1) / N + p2 * (1 - p2) / N)
ci = ((p2 - p1) - 1.96 * se_diff, (p2 - p1) + 1.96 * se_diff)

print(f"Control conversion: {p1:.2%}")
print(f"Treatment conversion: {p2:.2%}")
print(f"Relative uplift: {(p2 / p1 - 1):.1%}")
print(f"z = {z:.2f}, p-value = {p_value:.4f}")
print(f"95% CI for the difference: [{ci[0]:.2%}, {ci[1]:.2%}]")
print("Statistically significant" if p_value < 0.05 else "No significant difference detected")

# --- Planning: required sample size per group (alpha = 0.05, power = 80%) ---
def sample_size(p_base, mde_rel, alpha=0.05, power=0.8):
    p_new = p_base * (1 + mde_rel)
    z_a, z_b = stats.norm.ppf(1 - alpha / 2), stats.norm.ppf(power)
    var = p_base * (1 - p_base) + p_new * (1 - p_new)
    return math.ceil(((z_a + z_b) ** 2 * var) / (p_new - p_base) ** 2)

print("\nRequired sample size per group at 10% baseline conversion:")
for mde in (0.05, 0.10, 0.15):
    print(f"  expected uplift {mde:.0%}: {sample_size(0.10, mde):,} users per group")

# --- Chart ---
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(["Control", "Treatment"], [p1 * 100, p2 * 100], color=["#9aa5b1", "#2f80ed"])
ax.errorbar(["Control", "Treatment"], [p1 * 100, p2 * 100],
            yerr=[1.96 * math.sqrt(p * (1 - p) / N) * 100 for p in (p1, p2)],
            fmt="none", ecolor="black", capsize=5)
ax.set_ylabel("Conversion rate, %")
ax.set_title("A/B test: conversion rate with 95% CI")
plt.tight_layout()
plt.savefig("ab_result.png", dpi=150)
print("\nChart saved: ab_result.png")
