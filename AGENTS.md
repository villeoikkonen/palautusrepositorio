# Repository notes

- Each assignment with a `pyproject.toml` under `viikkoN/` is a separate `uv` project pinned to Python 3.14 via `.python-version`. Run commands from the assignment directory; there is no root test runner. `viikko2/kopio/` is an ignored copy.
- Reuse as much existing code as possible. Do not modify the game logic in `viikko7/kivi-paperi-sakset`.
- For projects declaring pytest, use `uv run pytest` (or `uv run pytest <test-file>`). Keep collection within one assignment: tests import local modules by bare name, and names like `kauppa` recur across projects.

## Robot suites

- CI (`.github/workflows/main.yml`) covers only `viikko3/login`. From that directory, run `uv sync`, then `uv run rfbrowser install chromium` (`uv run rfbrowser install --with-deps chromium` in Ubuntu CI), then `bash run_robot_tests.sh`.
- Run and test the login app on port 5001 instead of Flask's default 5000. The suite runner waits for HTTP 200 without a timeout, runs the suites headlessly, then kills the processes `lsof` finds on port 5001. Make sure that port is free first.
- For one login suite, start Flask with `uv run python src/index.py`, run `uv run robot --variable HEADLESS:true src/tests/register.robot` in a second shell from the same directory (or substitute `login.robot` or `home.robot`), then stop Flask.
- `viikko3/hello-robot`: `uv run robot src/tests` exercises `CounterLibrary.py` directly; no browser or server setup is needed.
- `viikko7/kivi-paperi-sakset`: `uv run robot --outputdir browser src/tests/web.robot` manages its own Flask process on port 5001. See the assignment's `README.md` for Chromium setup and headed runs.

## Assignment-specific checks

- `viikko2/nhl-reader` declares pylint but no pytest. Run `PYTHONPATH=src uv run python -m unittest discover -s src/tests -p '*_test.py'`; the filename does not match unittest's default pattern.
- `viikko4/verkkokauppa`: `uv run pytest src/tests/kauppa_test.py` tests the shop components directly with mocks. `src/index.py` wires them together for the demo.
- `viikko4/tdd-ostoskori`: focus with `uv run pytest src/tests/ostoskori_test.py`. Keep fixes minimal and leave `src/ostos.py`, `src/tuote.py`, and the tests alone unless explicitly asked.
- `viikko6/query-language`: run `PYTHONPATH=src uv run python -m unittest discover -s src/tests -v`. This uses a stub reader; the CLI fetches live NHL data. `QUERY_LANGUAGE.md` documents the parser grammar and matcher integration.
- `viikko7/kivi-paperi-sakset`: `uv run python src/web.py` starts the web UI on port 5001; keep the login app stopped while using it. The CLI remains `uv run python src/index.py`. Run `PYTHONPATH=src uv run python -m unittest discover -s src/tests` to compare web and CLI game behavior.
