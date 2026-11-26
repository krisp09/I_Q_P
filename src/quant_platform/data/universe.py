from pathlib import Path

import yaml

from quant_platform.core.enums import InstrumentType
from quant_platform.core.models import Instrument


def load_instrument_universe(path: str | Path) -> list[Instrument]:
    """Load configured indices, F&O symbols and watchlist from universe.yaml."""
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Universe configuration not found: {file_path}")
    raw = yaml.safe_load(file_path.read_text(encoding="utf-8")) or {}
    instruments: list[Instrument] = []
    seen: set[str] = set()

    for key, instrument_type in (
        ("indices", InstrumentType.INDEX),
        ("fno_symbols", InstrumentType.EQUITY),
        ("watchlist", InstrumentType.EQUITY),
    ):
        for value in raw.get(key, []):
            symbol = str(value).strip().upper()
            if symbol and symbol not in seen:
                instruments.append(
                    Instrument(symbol=symbol, instrument_type=instrument_type, exchange="NSE")
                )
                seen.add(symbol)
    return instruments
