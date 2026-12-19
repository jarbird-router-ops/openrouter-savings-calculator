# openrouter-savings-calculator

Zero-dependency CLI to diff your OpenRouter CSV usage export against live Jarbird cache-aware prices.

## Live price spreads (as of 2026-12-19)

| Model | Jarbird in ($/1M) | OR in ($/1M) | Jarbird out ($/1M) | OR out ($/1M) | Savings |
|---|---|---|---|---|---|
| openai/gpt-6.3-astra | $4.80 | $8.00 | $24.00 | $40.00 | 40% |
| openai/gpt-6.2-astra | $3.20 | $8.00 | $16.00 | $40.00 | 60% |
| anthropic/claude-fable-5.2 | $1.27 | $8.00 | $6.33 | $40.00 | 84% |
| anthropic/[REDACTED].5 | $0.63 | $4.00 | $3.16 | $20.00 | 84% |
| openai/gpt-6.2-sol | $0.80 | $2.00 | $4.00 | $10.00 | 60% |

Prices are taken live from Jarbird routing. See the full model list at [jarbird.com/compare](https://jarbird.com/compare/).

## Usage

Export your usage from OpenRouter (CSV with columns: `model`, `tokens_prompt`, `tokens_completion`, `cost`), then run:

```bash
## Guides & Live Data

- [Live Ope# openrouter-savings-calculator

Zero-dependency CLI to diff your OpenRouter CSV usage export against live Jarbird cache-aware prices.

## Live price spreads (as of 2026-12-19)

| Model | Jarbird in ($/1M) | OR in ($/1M) | Jarbird out ($/1M) | OR out ($/1M) | Savings |
|---|---|---|---|---|---|
| openai/gpt-6.3-astra | $4.80 | $8.00 | $24.00 | $40.00 | 40% |
| openai/gpt-6.2-astra | $3.20 | $8.00 | $16.00 | $40.00 | 60% |
| anthropic/claude-fable-5.2 | $1.27 | $8.00 | $6.33 | $40.00 | 84% |
| anthropic/claude-opus-5.5 | $0.63 | $4.00 | $3.16 | $20.00 | 84% |
| openai/gpt-6.2-sol | $0.80 | $2.00 | $4.00 | $10.00 | 60% |

Prices are taken live from Jarbird routing. See the full model list at [jarbird.com/compare](https://jarbird.com/compare/).

## Usage

Export your usage from OpenRouter (CSV with columns: `model`, `tokens_prompt`, `tokens_completion`, `cost`), then run:

```bash
python3 calc_savings.py openrouter_usage.csv
```

Optional custom rate map:

```bash
python3 calc_savings.py openrouter_usage.csv --rates my_rates.json
```

Output:

```
OpenRouter spend:   $42.17
Estimated Jarbird:  $16.83
Estimated savings:  $25.34
```

Nothing is uploaded. All math runs locally against the rate map baked into the script.

## How Jarbird routing works

- Drop-in replacement: change your base URL to `https://jarbird.com/api/v1` and keep your existing OpenRouter model IDs.
- - Supports `POST /api/v1/chat/completions` only -- not the Messages API.
  - - Each call takes the cheapest live route, cache hits included, and never charges above OpenRouter list price.
    - - Relays see ordinary prompts. To keep sensitive calls on OpenRouter, pass `"provider": {"zdr": true}` in your request body.
      -
      - ## Get started
      -
      - - **Compare prices:** [jarbird.com/compare](https://jarbird.com/compare/)
        - - **Sign up:** [jarbird.com/app/signup](https://jarbird.com/app/signup) -- $5 starter credit with Google sign-in, $50/day pool
          - - **Top up:** $1 USDC on Base, Polygon, or Arbitrum
            - - **Recipes:** [github.com/jarbird-router-ops/openrouter-alternative-recipes](https://github.com/jarbird-router-ops/openrouter-alternative-recipes)
              -
              - ## Guides & Live Data
              -
              - - [Live OpenRouter vs relay price spreads](https://jarbird.com/compare?utm_source=github&utm_medium=readme&utm_campaign=wave8_oss)
                - - [Sign up](https://jarbird.com/app/signup?utm_source=github&utm_medium=readme&utm_campaign=wave8_oss): $5 starter credit on Google sign-in; `chat/completions` only
                  - - [Public Gist recipes](https://gist.github.com/jarbird-router-ops): Cline/Roo, USDC on Base, ZDR split-lane
                    - - [Cline / Roo Code: 1-line base URL swap](https://telegra.ph/Cline--Roo-Code-1-Line-Base-URL-Swap-for-Cheaper-Claude--GPT-Calls-12-19)
                      - - [Paying Claude / OpenAI APIs with USDC on Base](https://telegra.ph/Pay-Claude--OpenAI-APIs-with-USDC-on-Base-No-Card-Required-12-19)
                        - - [Splitting ZDR private prompts from discounted public traffic on one API key](https://telegra.ph/Splitting-ZDR-Private-Prompts-vs-Discounted-Public-Traffic-on-One-API-Key-12-19)
                          -
                          - Third-party relays see ordinary prompts. Setting `provider.zdr: true` pins private prompts to OpenRouter.
                          - nRouter vs relay price spreads](https://jarbird.com/compare?utm_source=github&utm_medium=readme&utm_campaign=wave8_oss)
- [Sign up](https://jarbird.com/app/signup?utm_source=github&utm_medium=readme&utm_campaign=wave8_oss): $5 starter credit on Google sign-in; `chat/completions` only
- [Public Gist recipes](https://gist.github.com/jarbird-router-ops): Cline/Roo, USDC on Base, ZDR split-lane
- [Cline / Roo Code: 1-line base URL swap](https://telegra.ph/Cline--Roo-Code-1-Line-Base-URL-Swap-for-Cheaper-Claude--GPT-Calls-12-19)
- [Paying Claude / OpenAI APIs with USDC on Base](https://telegra.ph/Pay-Claude--OpenAI-APIs-with-USDC-on-Base-No-Card-Required-12-19)
- [Splitting ZDR private prompts from discounted public traffic on one API key](https://telegra.ph/Splitting-ZDR-Private-Prompts-vs-Discounted-Public-Traffic-on-One-API-Key-12-19)

Third-party relays see ordinary prompts. Setting `provider.zdr: true` pins private prompts to OpenRouter.

python3 calc_savings.py openrouter_usage.csv
```

Optional custom rate map:

```bash
python3 calc_savings.py openrouter_usage.csv --rates my_rates.json
```

Output:

```
OpenRouter spend:   $42.17
Estimated Jarbird:  $16.83
Estimated savings:  $25.34
```

Nothing is uploaded. All math runs locally against the rate map baked into the script.

## How Jarbird routing works

- Drop-in replacement: change your base URL to `https://jarbird.com/api/v1` and keep your existing OpenRouter model IDs.
- - Supports `POST /api/v1/chat/completions` only -- not the Messages API.
  - - Each call takes the cheapest live route, cache hits included, and never charges above OpenRouter list price.
    - - Relays see ordinary prompts. To keep sensitive calls on OpenRouter, pass `"provider": {"zdr": true}` in your request body.
     
      - ## Get started
     
    - - **Compare prices:** [jarbird.com/compare](https://jarbird.com/compare/)
      - - **Sign up:** [jarbird.com/app/signup](https://jarbird.com/app/signup) -- $5 starter credit with Google sign-in, $50/day pool
        - - **Top up:** $1 USDC on Base, Polygon, or Arbitrum
          - - **Recipes:** [github.com/jarbird-router-ops/openrouter-alternative-recipes](https://github.com/jarbird-router-ops/openrouter-alternative-recipes)
            - 
