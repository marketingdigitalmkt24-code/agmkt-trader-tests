# AGMKt Trader — Public Test Harness

This repository is a **public, non-production test workspace** for the private
[agmkt-trader](https://github.com/marketingdigitalmkt24-code/agmkt-trader) project.

## GitHub Actions execution

This repository is public and its workflow uses standard GitHub-hosted runners
(`ubuntu-latest`). Standard GitHub-hosted runner usage for public repositories
is free. This is why isolated tests run here rather than consuming the private
repository's included Actions minutes. This does not apply to paid larger runners
or external services.

## Scope

Only publish:
- Generic automated tests that do not reveal proprietary trading logic.
- Sanitized, non-confidential helper modules approved for public release.
- Synthetic fixtures with no real account, customer, broker, or trading data.
- Documentation for running these isolated tests.

Never publish:
- Signal-generation engines, strategy rules, thresholds, or proprietary algorithms.
- Broker integrations, account identifiers, operational logs, or real trading data.
- Supabase Edge Functions, private database schemas, production migrations, or secrets.
- API keys, access tokens, refresh tokens, passwords, or environment files.

## Safety boundary

This repository must never deploy to production, access a live broker account,
submit orders, run trading workers, or apply database migrations. Tests must use
synthetic data and local mocks only. The private repository remains the sole
source of truth.

## Current status

The initial commit establishes only a safe test harness. It does not contain
application code and does not claim that the trading system has passed tests.

## Run tests

```bash
python -m unittest discover -s tests -v
```

Before transferring any file to this repository, review it for proprietary
logic, sensitive data, dependencies, and licensing. Before transferring a
validated module back to the private repository, compare the exact file and
commit history and open a reviewed pull request there.
