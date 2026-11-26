from datetime import datetime
from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, model_validator

from quant_platform.core.enums import (
    DataSource,
    InstrumentType,
    OptionType,
    OrderSide,
    OrderStatus,
    SignalDirection,
    StrategyType,
)

PositiveDecimal = Annotated[Decimal, Field(gt=0)]
NonNegativeDecimal = Annotated[Decimal, Field(ge=0)]


class DomainModel(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        validate_assignment=True,
        use_enum_values=True,
    )


class MarketCandle(DomainModel):
    symbol: str = Field(min_length=1)
    timestamp: datetime
    timeframe: str = Field(min_length=1)
    open: PositiveDecimal
    high: PositiveDecimal
    low: PositiveDecimal
    close: PositiveDecimal
    volume: NonNegativeDecimal
    source: DataSource

    @model_validator(mode="after")
    def validate_ohlc_relationships(self):
        if self.high < max(self.open, self.close, self.low):
            raise ValueError("high must be >= open, close and low")
        if self.low > min(self.open, self.close, self.high):
            raise ValueError("low must be <= open, close and high")
        return self


class Instrument(DomainModel):
    symbol: str = Field(min_length=1)
    instrument_type: InstrumentType
    exchange: str = "NSE"
    lot_size: int = Field(default=1, gt=0)


class OptionContract(DomainModel):
    underlying: str = Field(min_length=1)
    expiry: datetime
    strike: PositiveDecimal
    option_type: OptionType
    lot_size: int = Field(gt=0)
    tick_size: PositiveDecimal


class TradeSignal(DomainModel):
    symbol: str = Field(min_length=1)
    direction: SignalDirection
    strategy: StrategyType
    timestamp: datetime
    score: int = Field(ge=0, le=100)
    rationale: list[str] = Field(default_factory=list)
    data_source: DataSource


class RiskPlan(DomainModel):
    entry_price: PositiveDecimal
    stop_loss: PositiveDecimal
    target_1: PositiveDecimal
    target_2: PositiveDecimal | None = None
    target_3: PositiveDecimal | None = None
    quantity: int = Field(gt=0)
    lot_size: int = Field(gt=0)
    planned_max_loss_inr: NonNegativeDecimal
    risk_reward: PositiveDecimal

    @model_validator(mode="after")
    def validate_long_option_plan(self):
        if self.stop_loss >= self.entry_price:
            raise ValueError("For a long option position, stop_loss must be below entry_price")
        if self.target_1 <= self.entry_price:
            raise ValueError("For a long option position, target_1 must exceed entry_price")
        if self.quantity % self.lot_size != 0:
            raise ValueError("quantity must be a whole multiple of lot_size")
        return self


class PaperOrder(DomainModel):
    order_id: str = Field(min_length=1)
    symbol: str = Field(min_length=1)
    side: OrderSide
    quantity: int = Field(gt=0)
    order_type: str = "market"
    status: OrderStatus = OrderStatus.PENDING
    submitted_at: datetime
    average_fill_price: PositiveDecimal | None = None
    execution_mode: str = "paper"

    @model_validator(mode="after")
    def enforce_paper_mode(self):
        if self.execution_mode != "paper":
            raise ValueError("Only paper execution is supported by this project")
        return self
