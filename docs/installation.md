# Installation and runtime prerequisites

## Offline pattern

The bundled social-post fixture is flattened with Python's standard library. It does not require snscrape, a social-media account, credentials, or network access:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional snscrape tool

The README identifies snscrape in a historical fleet Python environment but does not pin a version or dependency set. The upstream project and supported platform adapters have changed over time; do not install an unpinned package and claim compatibility. Consult the [snscrape upstream repository](https://github.com/JustAnotherArchivist/snscrape), select a known release/commit, review its maintenance status and platform adapter support, and record Python and dependency pins in a lockfile before live use.

Social platform access is subject to changing terms, rate limits, authentication requirements, and privacy constraints. Collect only content and accounts within an authorized scope, avoid bypassing access controls, and do not treat public visibility as blanket permission to republish personal data.

**Status: offline fixture runnable; snscrape release compatibility and live platform collection remain unverified.**
