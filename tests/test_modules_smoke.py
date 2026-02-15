import importlib


def test_modules_expose_run():
    modules = [
        "fraud_basic",
        "market_analysis",
        "aml_checker",
        "upi_growth",
        "upi_fraud_ml",
        "aeps_dashboard",
        "cybersecurity_risk",
        "bnpl_risk",
    ]

    for name in modules:
        mod = importlib.import_module(f"modules.{name}")
        assert hasattr(mod, "run"), f"modules.{name} should expose run()"
