from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, Field, ValidationError, field_validator

from quant_platform.core.exceptions import ConfigurationError


class RiskSettings(BaseModel):
    initial_capital_inr: float = Field(gt=0)
    risk_per_trade_pct: float = Field(gt=0, le=100)
    daily_loss_limit_inr: float = Field(gt=0)
    max_trades_per_day: int = Field(gt=0)
    max_open_positions: int = Field(gt=0)
    max_capital_allocation_pct: float = Field(gt=0, le=100)
    minimum_risk_reward: float = Field(gt=0)
    paper_trading_only: bool
    kill_switch_enabled: bool


class AppSettings(BaseModel):
    name: str
    environment: str
    timezone: str
    log_level: str


def load_yaml(path: str | Path) -> dict[str, Any]:
    config_path = Path(path)
    try:
        with config_path.open("r", encoding="utf-8") as file:
            content = yaml.safe_load(file)
    except FileNotFoundError as exc:
        raise ConfigurationError(f"Configuration file not found: {config_path}") from exc
    except yaml.YAMLError as exc:
        raise ConfigurationError(f"Invalid YAML in: {config_path}") from exc

    if not isinstance(content, dict):
        raise ConfigurationError(f"Configuration root must be a mapping: {config_path}")
    return content


def load_risk_settings(path: str | Path) -> RiskSettings:
    raw = load_yaml(path)
    try:
        return RiskSettings.model_validate(raw.get("risk", {}))
    except ValidationError as exc:
        raise ConfigurationError(f"Risk configuration validation failed: {exc}") from exc
