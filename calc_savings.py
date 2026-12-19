#!/usr/bin/env python3
"""Diff an OpenRouter usage CSV against live Jarbird rates. Runs locally, uploads nothing.
Usage: python3 calc_savings.py openrouter_usage.csv [--rates rates.json]
CSV columns: model, tokens_prompt, tokens_completion, cost
Rates are USD per 1M tokens (input, output), rounded to 2 decimals. Edit RATES or pass --rates.
"""
import csv, json, sys
RATES = {"openai/gpt-6.3-astra": (4.80, 24.00), "openai/gpt-6.2-astra": (3.20, 16.00), "anthropic/claude-fable-5.2": (1.27, 6.33), "anthropic/claude-opus-5.5": (0.63, 3.16), "openai/gpt-6.2-sol": (0.80, 4.00), "anthropic/claude-sonnet-5.5": (0.46, 2.30), "openai/gpt-6.1-sol": (0.55, 2.75), "anthropic/claude-haiku-5.5": (0.02, 0.12)}
num = lambda v: float(v or 0)
argv = sys.argv[1:]
rates_path = argv[argv.index("--rates") + 1] if "--rates" in argv else None
paths = [a for a in argv if not a.startswith("--") and a != rates_path]
len(paths) == 1 or sys.exit("usage: calc_savings.py openrouter_usage.csv [--rates rates.json]")
RATES.update({k: tuple(v) for k, v in json.load(open(rates_path)).items()} if rates_path else {})
rows = list(csv.DictReader(open(paths[0], newline="")))
price = lambda row: (num(row.get("tokens_prompt")) * RATES[row["model"].strip()][0] + num(row.get("tokens_completion")) * RATES[row["model"].strip()][1]) / 1e6 if row.get("model", "").strip() in RATES else num(row.get("cost"))
or_total = sum(num(r.get("cost")) for r in rows)
jb_total = sum(price(r) for r in rows)
unmapped = sorted({r.get("model", "").strip() for r in rows} - set(RATES))
print("OpenRouter spend:   $%.2f" % or_total)
print("Estimated Jarbird:  $%.2f" % jb_total)
print("Estimated savings:  $%.2f" % (or_total - jb_total))
unmapped and print("Unmapped models (kept at OpenRouter cost): " + ", ".join(unmapped))
