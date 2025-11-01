# Port Scanner

Simple Python port scanner.

## Files

- port_scanner.py
- common_ports.py
- main.py
- test_module.py

## How to run

1. Create a new repository on GitHub.
2. Clone it locally.
3. Copy these files into the repository root.

(Optional) Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Run example usage:

```bash
python main.py
```

Run tests:

```bash
python -m unittest test_module.py
```

## Notes

- The scanner uses TCP connect() attempts with a short timeout. Scanning ranges that include many ports or remote hosts may take time.
- Only use this scanner on systems you own or have permission to test.
