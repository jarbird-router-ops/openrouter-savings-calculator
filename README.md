# Check an OpenRouter cost estimate

This local script applies fixed, rounded token rates to a CSV. It ignores cache reads, writes and pricing tiers. Blank token counts can become zero. Unknown models keep their original cost. Treat the result as a scenario, never as proof of savings.

For repeated Claude Sonnet 5.5 prompts, use the [prompt caching calculator](https://jarbird.com/pricing/prompt-caching/?utm_source=github&utm_medium=readme&utm_campaign=calculator). Select **Jarbird misses** to see what happens when each call rewrites the prefix. It uses a dated price snapshot.

## Try a synthetic case

Save this as `usage.csv`.

```csv
model,tokens_prompt,tokens_completion,cost
demo/model,10000,1000,0.02
```

Save `{"demo/model":[2,10]}` as `rates.json`. The two numbers are input and output prices in USD per million tokens.

```sh
python3 -I -B calc_savings.py usage.csv --rates rates.json
```

The example costs $0.03 at the supplied rates, one cent more than the $0.02 recorded in the CSV. No API key or network is needed.

Keep real exports private. To compare actual bills, [match completed requests](https://jarbird.com/docs/openrouter-migration/?utm_source=github&utm_medium=readme&utm_campaign=calculator) and count every attempt.
