import pytest
from datetime import datetime

@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    reports_dir="reports"
    now=datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
    config.option.htmlpath =f"{reports_dir}/report_{now}.html"

@pytest.fixture(scope="session",autouse=True)
def setup_teardown():
    print("Setting up")
    yield
    print("tear down resources")