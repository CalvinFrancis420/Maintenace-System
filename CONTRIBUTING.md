# Contributing

Thanks for your interest in Maintenance System. Questions, bug reports, and improvements to the public examples are welcome.

## Before opening a pull request

- Open an issue first for larger changes so the scope can be discussed.
- Keep examples independent and runnable with Python's standard library.
- Use synthetic data. Do not include customer records, credentials, or other private information.
- Do not submit copied product code or third-party material unless you have permission to contribute it and identify its license.
- Run the checks below and describe what changed.

```powershell
python -m compileall -q examples tests
python -m unittest discover -s tests -v
```

## Contribution ownership

Accepted contributions become the property of the project owner under a separate signed rights-assignment agreement. Contact the owner through the project's GitHub profile to obtain and sign the agreement before a contribution is merged. Submitting a pull request does not by itself transfer ownership.

## License scope

The Apache 2.0 license applies only to marked files under `examples/`. It does not cover the complete Maintenance System application, executable, or brand. See [the licensing guide](docs/licensing.md).

