from datetime import datetime
from zoneinfo import ZoneInfo

import pytest

from quant_platform.core.enums import DataSource, InstrumentType
from quant_platform.core.models import Instrument
from quant_platform.data.providers.simulated import SimulatedMarketDataProvider
from quant_platform.data.universe import load_instrument_universe


@pytest.fixture
def instrument() -> Instrument:
    return Instrument(symbol="RELIANCE", instrument_type=InstrumentType.EQUITY)


def test_provider_returns_requested_number_of_candles(instrument):
    candles = SimulatedMarketDataProvider().get_candles(instrument, "5m", 30)
    assert len(candles) == 30
    assert all(candle.source == DataSource.SIMULATED for candle in candles)


def test_simulated_data_is_reproducible(instrument):
    provider = SimulatedMarketDataProvider(seed=7)
    first = provider.get_candles(instrument, "1d", 10, start_price=2500)
    second = provider.get_candles(instrument, "1d", 10, start_price=2500)
    assert [c.model_dump() for c in first] == [c.model_dump() for c in second]


def test_candles_have_valid_ohlc(instrument):
    candles = SimulatedMarketDataProvider().get_candles(instrument, "15m", 50)
    for candle in candles:
        assert candle.high >= max(candle.open, candle.close)
        assert candle.low <= min(candle.open, candle.close)
        assert candle.volume >= 0


def test_timestamps_are_timezone_aware(instrument):
    candles = SimulatedMarketDataProvider().get_candles(
        instrument, "1h", 3, start=datetime(2026, 1, 1, tzinfo=ZoneInfo("Asia/Kolkata"))
    )
    assert all(c.timestamp.tzinfo is not None for c in candles)


@pytest.mark.parametrize("timeframe", ["2m", "1M", "daily"])
def test_unsupported_timeframe_rejected(instrument, timeframe):
    with pytest.raises(ValueError, match="Unsupported timeframe"):
        SimulatedMarketDataProvider().get_candles(instrument, timeframe, 5)


def test_invalid_count_rejected(instrument):
    with pytest.raises(ValueError, match="count"):
        SimulatedMarketDataProvider().get_candles(instrument, "1d", 0)


def test_invalid_start_price_rejected(instrument):
    with pytest.raises(ValueError, match="start_price"):
        SimulatedMarketDataProvider().get_candles(instrument, "1d", 5, start_price=-1)


def test_universe_loader_deduplicates_and_normalizes(tmp_path):
    config = tmp_path / "universe.yaml"
    config.write_text(
        "indices:\n  - NIFTY 50\nfno_symbols:\n  - reliance\nwatchlist:\n  - RELIANCE\n  - INFY\n",
        encoding="utf-8",
    )
    instruments = load_instrument_universe(config)
    assert [item.symbol for item in instruments] == ["NIFTY 50", "RELIANCE", "INFY"]
