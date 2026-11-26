from enum import StrEnum


class SignalDirection(StrEnum):
    BULLISH_CE = "bullish_ce"
    BEARISH_PE = "bearish_pe"
    NO_TRADE = "no_trade"


class StrategyType(StrEnum):
    SWING = "swing"
    INTRADAY = "intraday"


class ExecutionMode(StrEnum):
    PAPER = "paper"


class OrderSide(StrEnum):
    BUY = "buy"
    SELL = "sell"


class OrderStatus(StrEnum):
    PENDING = "pending"
    OPEN = "open"
    PARTIALLY_FILLED = "partially_filled"
    FILLED = "filled"
    CANCELLED = "cancelled"
    REJECTED = "rejected"


class InstrumentType(StrEnum):
    EQUITY = "equity"
    INDEX = "index"
    OPTION = "option"


class OptionType(StrEnum):
    CE = "CE"
    PE = "PE"


class DataSource(StrEnum):
    SIMULATED = "simulated"
    HISTORICAL = "historical"
    BROKER_READ_ONLY = "broker_read_only"
