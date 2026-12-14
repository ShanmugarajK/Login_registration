# Question 3 – Login and Registration Selenium Automation

Python + Selenium + pytest automation for `https://qapracticehub.com/#forms`.

## Structure
- `config/locators.py`: centralized selectors
- `config/settings.py`: URL, waits, headless setting
- `pages/`: base, login, and registration page objects
- `tests/`: independent pytest scenarios
- `conftest.py`: browser fixture and teardown

## Setup (PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run
```powershell
python -m pytest -v
```

Show Chrome instead of headless:
```powershell
$env:HEADLESS="false"
python -m pytest -v
```

The test locators are based on the form identifiers present in the supplied assignment project. Verify them against the live DOM before submission because the website may change. Registration uses sample practice data.
