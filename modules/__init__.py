"""Package initializer for modules.

This file makes `modules` a package and re-exports module names so
`from modules import fraud_basic` continues to work.
"""
from . import (
    fraud_basic,
    market_analysis,
    aml_checker,
    upi_growth,
    upi_fraud_ml,
    aeps_dashboard,
    cybersecurity_risk,
    bnpl_risk,
)

__all__ = [
    "fraud_basic",
    "market_analysis",
    "aml_checker",
    "upi_growth",
    "upi_fraud_ml",
    "aeps_dashboard",
    "cybersecurity_risk",
    "bnpl_risk",
]
