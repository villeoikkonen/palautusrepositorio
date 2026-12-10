# Kivi–paperi–sakset: browser tests

From `viikko7/kivi-paperi-sakset`, install the test dependencies and Chromium once:

```sh
uv sync
uv run rfbrowser install chromium
```

On Linux, use `uv run rfbrowser install --with-deps chromium` if you also need the browser’s system packages.

Run the suite headlessly:

```sh
uv run robot --outputdir browser src/tests/web.robot
```

The suite starts and stops its own Flask app on port **5001**. Stop the login app or any other server using that port first. Open `browser/report.html` for the results or `browser/log.html` for the individual test steps.

To watch the browser, add `--variable HEADLESS:false` before the suite path. To run just one test, add `--test "Two Players Reveal Moves Only After Both Choose"`.
