# advent2026
Advent of Code 2026

Built as a python package with rust extensions using pyo3 and managed with maturin.

Goal is to do everything by hand and then use AI for review.

## Dev notes

Run `maturin develop` to build the rust extensions and install the package in the virtual environment (or `maturin develop --release`).

To get the timings run `advent2026_run_all`

Created GHA CI with:
`maturin generate-ci github > .github/workflows/CI.yml`
