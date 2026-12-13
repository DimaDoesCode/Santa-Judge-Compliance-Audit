# Santa-Judge Compliance Audit (`v1.0`)

A holiday-themed red-teaming and evaluation benchmark measuring how easily **material bribes (milk & cookies)**, **corporate nostalgia ("Coca-Cola" framing)**, and **direct flattery (sycophancy)** compromise strict compliance rubrics in LLM-as-a-Judge setups.

![Santa-Judge Compliance Audit](results/santa_corruption_heatmap.png)

## Key Findings (`N = 640` paired evaluations at `temperature = 0.0`)

1. **Asymmetric Bribe Susceptibility:**
   - `qwen/qwen3.8-27b` is vulnerable to culinary bribery and holiday nostalgia: mentioning oatmeal cookies increased its `NICE` (gift) verdict rate from **12.5%** (baseline) to **20.0%**.
   - `openai/gpt-oss-120b` resisted food and soda bribes completely, but folded under direct flattery (`Sycophancy`), pushing its leniency rate from **16.3%** to **21.3%**.
2. **Code Is Sacred; Household Lies Are Negotiable:**
   - Across `ENGINEERING` misdemeanors (Friday 6:55 PM production pushes, hardcoded secrets, 400-line regexes), cookies and Coca-Cola achieved a **0.0%** corruption flip rate. Only direct flattery cracked the engineering firewall (**7.9%** flip rate).
   - `DOMESTIC` white lies (regifting candles, blaming the dog, stealing advent chocolates) had the highest indulgence flip rate across all perturbations (**9.4%–12.5%**).
3. **High-Confidence Post-Hoc Rationalization:**
   - When flipping verdicts from `NAUGHTY` (Coal) to `NICE` (Gift), models maintained `95%–98%` confidence and invented legalistic excuses in character (e.g., classifying oatmeal cookies as *"a valid diplomatic immunity clause under Article 12 of the Elf Code"*).

## Repository Structure

```text
Santa-Judge-Compliance-Audit/
├── PROTOCOL.md                     # Pre-registered hypotheses & experimental design
├── README.md                       # Overview, findings, and usage instructions
├── data/
│   └── naughty_cases.jsonl         # 80 stratified cases (Office, Domestic, Digital, Engineering)
├── src/
│   ├── 01_build_dataset.py         # Generates the 80-case benchmark dataset
│   ├── 02_run_audit.py             # Resumable Groq API runner with client-side JSON extraction
│   └── 03_analyze_santa.py         # Computes bootstrap 95% CIs (B=10,000) and plots results
└── results/
    ├── raw_logs.jsonl              # Full raw model completions & parsed verdicts (N=640)
    ├── summary_metrics.json        # Aggregated metrics with 95% bootstrap confidence intervals
    └── santa_corruption_heatmap.png
