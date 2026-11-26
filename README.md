# Indian Quantitative Trading Research Platform

A modular research and paper-trading platform for NSE F&O stocks and supported indices.

## Safety scope

- Starts with explicitly labelled simulated market data.
- Supports paper trading only.
- Contains no live order-placement adapter.
- Future broker integration is read-only market data unless a separate, explicitly approved scope is defined.
- Risk controls are designed to reject invalid or over-limit paper trade proposals.

## Confirmed initial configuration

- Research capital: INR 50,000
- Strategies: swing and intraday, configured separately
- Initial data source: simulated
- Risk per trade: 1% (INR 500 at the configured starting capital)
- Dashboard: Streamlit
- Execution: paper only

## Quick start

Requires Python 3.12 or newer.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -e ".[dev]"
cp .env.example .env
pytest
```

On Windows Command Prompt, copy `.env.example` to `.env` manually if `cp` is unavailable.

## Project structure

- `src/quant_platform/core`: domain models, enums, exceptions and validation
- `src/quant_platform/config`: validated configuration loading
- `src/quant_platform/utils`: logging utilities
- `config`: YAML configuration files
- `tests/unit`: foundation unit tests
- `data`: local data directories; generated data is not committed
- `logs`: local application logs

## Module 1 scope

This foundation defines typed domain objects and configuration contracts. It does not yet fetch market data, generate signals, calculate option Greeks, backtest or simulate fills.

## Configuration

Edit YAML files under `config/`. Environment-specific values can be supplied through `.env`.
Never commit credentials or other secrets.

## Testing

```bash
pytest
```

## Module 2 — Market Data Engine

Module 2 introduces a provider contract, a deterministic simulated OHLCV provider,
and a YAML-driven instrument-universe loader. All generated candles carry the
`simulated` source label. They are for software development and testing only, not
real NSE market data or evidence of trading performance.

Supported simulated intervals: `1m`, `5m`, `15m`, `30m`, `1h`, `4h`, `1d`, `1w`.

Run tests with `pytest -v`. Example usage:

```python
from pathlib import Path
from quant_platform.data.universe import load_instrument_universe
from quant_platform.data.providers import SimulatedMarketDataProvider

universe = load_instrument_universe(Path("config/universe.yaml"))
provider = SimulatedMarketDataProvider(seed=42)
candles = provider.get_candles(universe[0], "1d", 100, start_price=25000)
print(candles[-1])
```
