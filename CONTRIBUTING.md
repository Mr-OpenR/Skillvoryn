# Contributing to Skillvoryn

Use a small, synthetic example to describe a reproducible problem. State the operating system, processor, browser and application version. Keep client files and credentials out of reports.

## Local checks

Use Go 1.27, Node 24 and Python 3.11 or newer. All runtime web assets are included.

```sh
python3 prepare_model.py
go test ./...
node --test tests/*.test.cjs
go build -o skillvoryn .
python3 portable.py /tmp/Skillvoryn.html
```

With Python Playwright and Chromium installed, run the two export checks on Linux or macOS.

```sh
python3 tests/browser-smoke.py ./skillvoryn
python3 tests/browser-smoke.py /tmp/Skillvoryn.html
```

Open a focused pull request explaining the user-facing change, local checks and remaining gaps. Include synthetic screenshots for interface changes. For third-party updates, record provenance, versions, hashes and redistribution terms in the notices. Preserve offline behavior and avoid new network requests without an explicit user action.
