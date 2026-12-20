# sharp-log-tailer

> Lightweight Python CLI utility (0ddae2) for log tailer with clean stdout formatting.

## Installation

```bash
git clone https://github.com/sawyeringram/sharp-log-tailer.git
cd sharp-log-tailer
pip install .
```

## Usage

```bash
log-tailer --input "cobalt, prism, orbit"
log-tailer --verbose
```

## Highlights

- Build `0.6.5` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 sawyeringram.
