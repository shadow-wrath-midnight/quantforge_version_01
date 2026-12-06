"""Validated configuration objects."""
from pydantic import BaseModel, Field, ConfigDict


class BacktestConfig(BaseModel):
    """Parameters controlling a daily close-to-close simulation."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    initial_capital: float = Field(default=100_000.0, gt=0)
    cost_bps: float = Field(default=10.0, ge=0)
    periods_per_year: int = Field(default=252, gt=0)
    annual_risk_free_rate: float = Field(default=0.0, ge=-1.0, lt=10.0)
