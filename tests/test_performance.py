"""Response-time checks: each endpoint must stay inside its budget at the 90th percentile.

These are light latency guards for CI, not load tests. Budgets can be changed per environment
with MAX_RESPONSE_MS (default 3000 ms; the practice API runs on a shared free host).
"""

import math
import os

import allure
import pytest

SAMPLES = int(os.getenv("PERF_SAMPLES", "5"))
BUDGET_MS = float(os.getenv("MAX_RESPONSE_MS", "3000"))


def p90(values_ms: list[float]) -> float:
    ordered = sorted(values_ms)
    return ordered[max(0, math.ceil(0.9 * len(ordered)) - 1)]


def _measure(call) -> list[float]:
    call()  # warm-up: the free host may be waking up
    timings = []
    for _ in range(SAMPLES):
        resp = call()
        assert resp.status_code < 500, resp.text
        timings.append(resp.elapsed.total_seconds() * 1000)
    allure.attach(
        "\n".join(f"{t:.0f} ms" for t in timings) + f"\np90: {p90(timings):.0f} ms",
        name="timings",
    )
    return timings


@allure.feature("Performance")
@pytest.mark.performance
@pytest.mark.parametrize(
    "endpoint",
    ["health", "get_booking", "list_ids", "auth"],
)
def test_endpoint_p90_within_budget(endpoint, anonymous_api, auth_client, settings, booking):
    calls = {
        "health": anonymous_api.health,
        "get_booking": lambda: anonymous_api.get_booking(booking["id"]),
        "list_ids": lambda: anonymous_api.list_ids(firstname=booking["payload"]["firstname"]),
        "auth": lambda: auth_client.create_token(settings.username, settings.password),
    }
    timings = _measure(calls[endpoint])
    assert p90(timings) <= BUDGET_MS, f"{endpoint} p90 {p90(timings):.0f} ms > {BUDGET_MS:.0f} ms"


def test_p90_helper():
    assert p90([100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]) == 900
    assert p90([50]) == 50
