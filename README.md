# API test automation framework (Python, pytest, requests)

[![api-tests](https://github.com/shashimittewad9/api-automation-framework/actions/workflows/api-tests.yml/badge.svg)](https://github.com/shashimittewad9/api-automation-framework/actions/workflows/api-tests.yml)
[![Allure report](https://img.shields.io/badge/Allure-live%20report-orange)](https://shashimittewad9.github.io/api-automation-framework/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Live test report:** https://shashimittewad9.github.io/api-automation-framework/ (updated after every run on `main` and every weekday morning)

REST API tests for the public practice API [Restful Booker](https://restful-booker.herokuapp.com),
built with **pytest** and **requests** in a layered client design.

## What it shows

| Area | How |
|---|---|
| Client layer | `clients/base_client.py` holds the session, timeout and logging; one class per service |
| Auth handled once | A session fixture gets the token; `api` and `anonymous_api` clients for allowed and forbidden calls |
| CRUD coverage | Create, read, list with filters, full update, partial update, delete |
| Negative tests | Missing token, unknown IDs, missing fields, bad credentials |
| Token security | Tampered and unknown tokens rejected, a new token per login, Basic auth accepted and checked (`tests/test_token_security.py`) |
| Response-time budgets | 90th percentile per endpoint over repeated calls, budget set with `MAX_RESPONSE_MS` (`tests/test_performance.py`) |
| Contract checks | JSON Schema validation of response bodies (`schemas/`) |
| Test data | Faker data factory plus data-driven JSON cases |
| Clean-up | Fixtures delete what each test creates |
| Reporting | Allure with every request and response attached, JUnit summary in the Actions run |
| Logging | Method, path, status and time for every call in `reports/api-run.log` |
| Config per environment | `config/qa.env`, `config/staging.env`, picked with `ENV=` |
| CI | GitHub Actions on push, pull request and weekday mornings; the Allure report (with trend) is published to GitHub Pages |
| Docker | `python:3.12-slim` image |

## Project structure

```
api-automation-framework/
├── clients/             # base_client.py, auth_client.py, booking_client.py
├── config/              # settings.py + one .env file per environment
├── schemas/             # JSON schemas for responses
├── tests/               # health, auth, booking CRUD, negative, token security, performance
├── test_data/           # invalid_auth.json
├── utils/               # data factory, schema check, logger
├── conftest.py          # token, clients and booking fixtures
├── pytest.ini
├── Dockerfile
└── .github/workflows/api-tests.yml
```

## Run it locally

You need **Python 3.11 or newer** and **Git**.

```bash
git clone https://github.com/shashimittewad9/api-automation-framework.git
cd api-automation-framework
```

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then run:

```bash
pytest                 # everything
pytest -m smoke        # quick checks
pytest -m negative     # error handling
pytest -m security     # token and auth rules
pytest -m performance  # response-time budgets
pytest -n 4            # in parallel
pytest -v -k booking   # only tests with "booking" in the name
```

Switch environment: `ENV=staging pytest` on macOS or Linux, `$env:ENV="staging"; pytest` in PowerShell.

Report: install the [Allure CLI](https://allurereport.org/docs/install/), then
`allure serve reports/allure-results`. Every request and response is attached to its test.

## Run it in Docker

```bash
docker build -t api-tests .
docker run --rm api-tests
```

## CI

Every push to `main`, and every weekday at 9:00 IST, runs lint and the suite. The Allure report is
published to [GitHub Pages](https://shashimittewad9.github.io/api-automation-framework/).

To run one group by hand: **Actions** > **api-tests** > **Run workflow**, and type a marker such as
`security` or `performance`.

## Author

Shashikant Mittewad, Senior SDET / QA Automation Engineer
[Portfolio](https://shashimittewad9.github.io/) · [LinkedIn](https://www.linkedin.com/in/shashikant-mittewad)

## License

MIT, see [LICENSE](LICENSE).
