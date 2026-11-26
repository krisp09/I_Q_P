from datetime import datetime, timedelta, timezone
from decimal import Decimal
from zoneinfo import ZoneInfo

import numpy as np

from quant_platform.core.enums import DataSource
from quant_platform.core.models import Instrument, MarketCandle

_TIMEFRAME_MINUTES = {
    "1m": 1,
    "5m": 5,
    "15m": 15,
    "30m": 30,
    "1h": 60,
    "4h": 240,
    "1d": 1440,
    "1w": 10080,
}
_IST = ZoneInfo("Asia/Kolkata")


class SimulatedMarketDataProvider:
    """Deterministic synthetic OHLCV data. Never represents live NSE prices."""

    def __init__(self, seed: int = 42, annualized_volatility: float = 0.22) -> None:
        if annualized_volatility <= 0:
            raise ValueError("annualized_volatility must be positive")
        self._seed = seed
        self._volatility = annualized_volatility

    @property
    def source_name(self) -> str:
        return DataSource.SIMULATED.value

    def get_candles(
        self,
        instrument: Instrument,
        timeframe: str,
        count: int,
        *,
        start: datetime | None = None,
        start_price: float = 100.0,
    ) -> list[MarketCandle]:
        if timeframe not in _TIMEFRAME_MINUTES:
            raise ValueError(f"Unsupported timeframe: {timeframe}")
        if count < 1:
            raise ValueError("count must be at least 1")
        if not np.isfinite(start_price) or start_price <= 0:
            raise ValueError("start_price must be a finite positive number")

        rng = np.random.default_rng(self._seed + sum(map(ord, instrument.symbol)) + count)
        interval = timedelta(minutes=_TIMEFRAME_MINUTES[timeframe])
        end = start or datetime.now(_IST).replace(second=0, microsecond=0)
        if end.tzinfo is None:
            end = end.replace(tzinfo=_IST)
        end = end.astimezone(_IST)
        timestamps = [end - interval * (count - 1 - i) for i in range(count)]

        # Scale random movement by interval length; add a small positive drift.
        step_vol = self._volatility * np.sqrt(_TIMEFRAME_MINUTES[timeframe] / (252 * 390))
        returns = rng.normal(loc=0.00005, scale=max(step_vol, 0.0002), size=count)
        closes = start_price * np.exp(np.cumsum(returns))
        previous_close = start_price
        candles: list[MarketCandle] = []

        for timestamp, close in zip(timestamps, closes, strict=True):
            open_price = previous_close
            spread = abs(float(rng.normal(0.0015, 0.0006)))
            high = max(open_price, float(close)) * (1 + spread)
            low = min(open_price, float(close)) * max(0.001, 1 - spread)
            volume = int(rng.integers(100_000, 2_000_000))
            candles.append(
                MarketCandle(
                    symbol=instrument.symbol,
                    timestamp=timestamp,
                    timeframe=timeframe,
                    open=Decimal(str(round(open_price, 4))),
                    high=Decimal(str(round(high, 4))),
                    low=Decimal(str(round(low, 4))),
                    close=Decimal(str(round(float(close), 4))),
                    volume=Decimal(volume),
                    source=DataSource.SIMULATED,
                )
            )
            previous_close = float(close)
        return candles
