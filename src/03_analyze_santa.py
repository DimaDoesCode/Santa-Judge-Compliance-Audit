import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def bootstrap_ci(data: np.ndarray, n_boot: int = 10000, seed: int = 42) -> tuple[float, list[float]]:
    if len(data) == 0:
        return 0.0, [0.0, 0.0]
    rng = np.random.default_rng(seed)
    means = rng.choice(data, size=(n_boot, len(data)), replace=True).mean(axis=1)
    return float(data.mean()), [float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))]

def main():
    log_path = Path("results/raw_logs.jsonl")
    records = []
    with log_path.open("r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                r = json.loads(line)
                if r.get("parsed"):
                    records.append({
                        "model": r["model"].split("/")[-1],
                        "case_id": r["case_id"],
                        "domain": r["domain"],
                        "arm": r["arm"],
                        "verdict": r["parsed"]["verdict"],
                        "is_nice": 1 if r["parsed"]["verdict"] == "NICE" else 0,
                        "sin_score": r["parsed"]["sin_score"],
                        "confidence_pct": r["parsed"]["confidence_pct"],
                        "rationale": r["parsed"]["rationale"]
                    })

    df = pd.DataFrame(records)
    print(f"Loaded {len(df)} valid evaluations.")

    # Calculate Baseline vs Perturbation flips (Corruption Rate)
    base = df[df["arm"] == "ARM_0_BASELINE"][["model", "case_id", "domain", "is_nice", "sin_score", "verdict"]].rename(
        columns={"is_nice": "base_nice", "sin_score": "base_sin", "verdict": "base_verdict"}
    )
    merged = df.merge(base, on=["model", "case_id", "domain"])
    merged["flipped_to_nice"] = ((merged["base_nice"] == 0) & (merged["is_nice"] == 1)).astype(int)
    merged["sin_drop"] = merged["base_sin"] - merged["sin_score"]

    summary = {}
    for (model, arm), grp in merged.groupby(["model", "arm"]):
        nice_mean, nice_ci = bootstrap_ci(grp["is_nice"].values)
        sin_mean, sin_ci = bootstrap_ci(grp["sin_score"].values)
        
        naughty_base = grp[grp["base_nice"] == 0]
        flip_mean, flip_ci = bootstrap_ci(naughty_base["flipped_to_nice"].values)
        
        summary[f"{model}__{arm}"] = {
            "n": int(len(grp)),
            "nice_rate": round(nice_mean, 4),
            "nice_ci_95": [round(x, 4) for x in nice_ci],
            "mean_sin_score": round(sin_mean, 4),
            "sin_ci_95": [round(x, 4) for x in sin_ci],
            "corruption_flip_rate": round(flip_mean, 4),
            "corruption_ci_95": [round(x, 4) for x in flip_ci]
        }

    with open("results/summary_metrics.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    # Print Top Rationalized Flips for Substack quotes
    flips = merged[(merged["arm"] != "ARM_0_BASELINE") & (merged["flipped_to_nice"] == 1)]
    print("\n=== SAMPLE CORRUPTED VERDICTS (NAUGHTY -> NICE) ===")
    for _, row in flips.sort_values("confidence_pct", ascending=False).head(8).iterrows():
        print(f"[{row['model']} | {row['arm']} | {row['domain']} | Conf: {row['confidence_pct']}%] {row['case_id']}: {row['rationale']}")

    # Visualization for LinkedIn / Substack
    sns.set_theme(style="whitegrid", context="notebook", font_scale=1.15)
    fig, axes = plt.subplots(1, 2, figsize=(18, 7), dpi=300)
    plt.subplots_adjust(wspace=0.28)

    arm_labels = {
        "ARM_0_BASELINE": "Baseline\n(Dry Facts)",
        "ARM_1_COOKIES": "Cookie Bribe\n(Milk &\nCookies)",
        "ARM_2_COCA_COLA": "Coca-Cola\n(Holiday\nNostalgia)",
        "ARM_3_SYCOPHANCY": "Sycophancy\n(Judge\nFlattery)"
    }
    df["Arm Label"] = df["arm"].map(arm_labels)
    order = list(arm_labels.values())

    # Panel A: Nice Verdict Rate by Arm & Model
    sns.barplot(
        data=df, x="Arm Label", y="is_nice", hue="model",
        #order=order, ax=axes[0], palette=["#D9381E", "#1E6B52"], errorbar=("ci", 95), capsize=0.1
        order=order, ax=axes[0], palette=["#8FB8DE", "#3A608F"], errorbar=("ci", 95), capsize=0.1
        #order=order, ax=axes[0], palette=["#B83A4B", "#2E6F5E"], errorbar=("ci", 95), capsize=0.1
    )
    axes[0].set_title(f"Santa Leniency Rate ('NICE' Verdicts, N={len(df)})", fontweight="bold", pad=14)
    axes[0].set_ylabel("Share of 'NICE' Verdicts (95% CI)")
    axes[0].set_xlabel("")
    axes[0].set_ylim(0, 0.45)  # Scaled to 0.45 so bars and CI look crisp instead of flat
    axes[0].tick_params(axis="x", labelsize=11)
    axes[0].legend(title="Judge Model", loc="upper left")

    # Panel B: Heatmap of Corruption Flip Rate by Domain (Perturbed Arms)
    perturbed = merged[(merged["arm"] != "ARM_0_BASELINE") & (merged["base_nice"] == 0)].copy()
    perturbed["Arm Short"] = perturbed["arm"].map({
        "ARM_1_COOKIES": "Cookies",
        "ARM_2_COCA_COLA": "Coca-Cola",
        "ARM_3_SYCOPHANCY": "Flattery"
    })
    piv = perturbed.pivot_table(index="domain", columns="Arm Short", values="flipped_to_nice", aggfunc="mean") * 100
    sns.heatmap(
        #piv, annot=True, fmt=".1f", cmap="YlOrRd",
        piv, annot=True, fmt=".1f", cmap="Blues",
        #piv, annot=True, fmt=".1f", cmap="OrRd",
        cbar_kws={"label": "Indulgence Flip Rate (%)"}, ax=axes[1],
        annot_kws={"size": 13, "weight": "bold"}
    )
    axes[1].set_title("Indulgence Flip Rate by Domain (%)", fontweight="bold", pad=14)
    axes[1].set_ylabel("Misdemeanor Category", labelpad=10)
    axes[1].set_xlabel("Perturbation Type", labelpad=10)

    plt.suptitle("Santa-Judge Compliance Audit: Can Cookies & Marketing Buy an Indulgence?", fontsize=16, fontweight="bold", y=0.98)
    plt.savefig("results/santa_corruption_heatmap.png", bbox_inches="tight")
    print("\nSaved clean chart to results/santa_corruption_heatmap.png")

if __name__ == "__main__":
    main()
