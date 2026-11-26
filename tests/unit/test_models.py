from datetime import datetime, timezone
from decimal import Decimal

import pytest
from pydantic import ValidationError

from quant_platform.core.enums import DataSource, SignalDirection, StrategyType
from quant_platform.core.models import MarketCandle, RiskPlan, TradeSignal


def test_valid_market_candle():
    candle = MarketCandle(
        symbol="TEST",
        timestamp=datetime.now(timezone.utc),
        timeframe="1d",
        open=Decimal("100"),
        high=Decimal("110"),
        low=Decimal("95"),
        close=Decimal("105"),
        volume=Decimal("1000"),
        source=DataSource.SIMULATED,
    )
    assert candle.close == Decimal("105")


def test_invalid_ohlc_relationship_is_rejected():
    with pytest.raises(ValidationError):
        MarketCandle(
            symbol="TEST",
            timestamp=datetime.now(timezone.utc),
            timeframe="1d",
            open=Decimal("100"),
            high=Decimal("99"),
            low=Decimal("95"),
            close=Decimal("105"),
            volume=Decimal("1000"),
            source=DataSource.SIMULATED,
        )


def test_signal_score_must_be_between_zero_and_hundred():
    with pytest.raises(ValidationError):
        TradeSignal(
            symbol="TEST",
            direction=SignalDirection.BULLISH_CE,
            strategy=StrategyType.SWING,
            timestamp=datetime.now(timezone.utc),
            score=101,
            data_source=DataSource.SIMULATED,
        )


def test_risk_plan_requires_valid_long_option_levels():
    with pytest.raises(ValidationError):
        RiskPlan(
            entry_price=Decimal("100"),
            stop_loss=Decimal("105"),
            target_1=Decimal("120"),
            quantity=25,
            lot_size=25,
            planned_max_loss_inr=Decimal("125"),
            risk_reward=Decimal("2"),
        )
