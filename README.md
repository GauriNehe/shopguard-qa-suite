# ShopGuard: Hybrid UI & API QA Automation Suite

Automated End-to-End UI and REST API testing suite built with **Python, Playwright, Pytest, and Requests**, integrated with **GitHub Actions CI/CD**.

## Run Locally
```bash
pip install -r requirements.txt
playwright install chromium
pytest -v --html=report.html --self-contained-html
```
