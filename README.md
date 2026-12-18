![RGL Guardian](docs/banner.svg)

# RGL Guardian
**Evidence before action.**

[Polski](README.pl.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Read-only correlation of heartbeat, transport and integrity evidence. Stale data is never proof of a failure.

![Illustrated evidence flow](docs/flow.svg)

## Quick start

Python 3.9+, standard library only.

    git clone https://github.com/RGL-Ai-Lab/RGL-Guardian.git
    cd RGL-Guardian
    python3 guardian.py examples/healthy.json --now 1000

The bundled example is synthetic; explicit time makes it reproducible. For actual inputs omit --now. Inspect the example schema and tests before integration.

## Scope and limitations

Accepts caller-provided observations. It does not collect credentials, contact hosts, authenticate the input, or perform repairs. Two distinct observations strengthen a diagnosis but cannot establish physical failure.

## Tests

    python3 -m unittest -v

Version 0.1.0 — standalone extraction, not the private RGL production system.

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)
