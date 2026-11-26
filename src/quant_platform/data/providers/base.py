from datetime import datetime
from typing import Protocol

from quant_platform.core.models import Instrument, MarketCandle


class MarketDataProvider(Protocol):
    """Contract implemented by every market-data source."""

    @property
    def source_name(self) -> str: ...

    def get_candles(
        self,
        instrument: Instrument,
        timeframe: str,
        count: int,
        *,
        start: datetime | None = None,
        start_price: float = 100.0,
    ) -> list[MarketCandle]: ...
