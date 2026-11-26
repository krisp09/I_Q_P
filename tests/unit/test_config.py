from pathlib import Path

import pytest

from quant_platform.config.loader import load_risk_settings, load_yaml
from quant_platform.core.exceptions import ConfigurationError


ROOT = Path(__file__).resolve().parents[2]


def test_load_risk_configuration():
    settings = load_risk_settings(ROOT / "config" / "risk.yaml")
    assert settings.initial_capital_inr == 50000
    assert settings.risk_per_trade_pct == 1.0
    assert settings.paper_trading_only is True


def test_missing_yaml_raises_domain_exception(tmp_path):
    with pytest.raises(ConfigurationError):
        load_yaml(tmp_path / "missing.yaml")
