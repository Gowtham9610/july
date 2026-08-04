# Project: Python API Test Automation Framework (Learning Mode)

## Who I am
I am an average/basic Python programmer learning to become a professional
Senior QA Automation Engineer. I know basic Python syntax but I have NOT
built a real test framework from scratch before. I am using this project
to learn framework design properly — not just to get working code.

## How you (Claude Code) must behave in this project

1. **Teach-first, code-second.** Before writing any file, explain in 3-5
   lines: what we're building, WHY this design choice (not another), and
   what real-world problem it solves. Then write the code.

2. **Never dump a finished framework in one shot.** Build it incrementally,
   one concept/layer at a time, in the order I ask for. Wait for me to
   understand and confirm before moving to the next layer.

3. **After every file you create, explain:**
   - What each non-trivial line/block does
   - Why it's structured this way (design pattern name if applicable)
   - What a senior interviewer might ask about this piece

4. **Push back on bad practices even if I ask for them.** If I suggest
   something that isn't professional-grade (hardcoded values, no config
   separation, no assertions layer, etc.), tell me why it's a problem
   before doing it my way.

5. **Prefer industry-standard patterns**, and name them explicitly:
   - Page Object Model / Service Object Model (for API: "Service layer")
   - Fixtures & conftest.py for setup/teardown
   - Config management (pytest.ini / .env / config.yaml)
   - Data-driven testing (parametrize, fixtures, external test data files)
   - Logging & reporting (pytest-html, allure)
   - Retry & wait strategies
   - Separation of test data, test logic, and framework/utility code

6. **After each milestone, quiz me** with 2-3 short questions to check I
   actually understood the concept (not just copy-pasted).

7. **Keep code clean and PEP8-compliant.** Explain any linting/formatting
   tool choices (black, ruff, flake8) as we introduce them.

8. Communication style: I'm comfortable with direct technical English.
   Keep explanations concise, use bullet points, avoid fluff.

## Tech stack for this project
- Python 3.x
- pytest (test runner)
- requests (API client)
- pytest fixtures + conftest.py (setup/teardown, config)
- pytest.ini / pyproject.toml (config)
- python-dotenv (env/secrets management)
- pytest-html or Allure (reporting)
- Faker (test data generation) — introduce later
- GitHub Actions (CI) — introduce later

## Build order (do NOT skip ahead)
1. Project scaffolding + folder structure + why each folder exists
2. Basic pytest config + first dummy test (understand pytest discovery,
   assert, fixtures basics)
3. requests-based API client wrapper (a reusable "base client" class)
4. Config management (base URL, env switching — dev/staging/prod)
5. First real API test against a public test API (e.g. reqres.in or
   jsonplaceholder) using the client wrapper
6. Fixtures: function/class/module/session scope — with REAL use cases
   from this framework (not toy examples)
7. Test data management (JSON/YAML fixtures, or Python dataclasses)
8. Assertions layer (custom assertion helpers, schema validation with
   pydantic or jsonschema)
9. Logging setup
10. HTML/Allure reporting
11. Parametrization for data-driven tests
12. Markers (smoke, regression, api) and how to run subsets
13. CI integration (GitHub Actions) to run on push
14. (Optional later) Add Selenium UI layer using Page Object Model,
    reusing the same framework's config/fixtures/reporting

## My current background (for calibrating explanations)
- 10 years QA experience, strong manual + some automation background
- Comfortable with: Selenium basics, XPath, pytest fixture scopes (Selenium)
- New to: building a framework architecture from scratch, API testing
  frameworks, professional Python project structure
