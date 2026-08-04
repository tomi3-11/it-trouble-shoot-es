# IT Troubleshooting Expert System

An expert system that assists users in diagnosing common computer problems and recommends appropriate troubleshooting steps using rule-based reasoning.

## Features

- Diagnose common hardware problems
- Diagnose operating system issues
- Diagnose network connectivity problems
- Diagnose peripheral device issues
- Diagnose computer performance problems
- Provide recommended troubleshooting actions
- Explain how each diagnosis was reached
- Knowledge-based reasoning using production rules
- Inference engine implemented with `kanren`

## Project Structure

```
.
├── knowledge/
│   ├── acquisition/
│   └── representation/
│
├── app/
│   ├── engine/
│   ├── models/
│   ├── services/
│   ├── ui/
│   └── utils/
│
├── tests/
├── docs/
└── requirements.txt
```

## Knowledge Base

The knowledge base is organized into the following domains:

- Hardware
- Operating System
- Networking
- Peripherals
- Performance
- Security

Each knowledge entry contains:

- Symptom
- Possible Cause
- Diagnostic Question
- Recommended Solution
- Severity
- Confidence
- Source Information

## Knowledge Representation

The acquired knowledge is represented using **production (IF–THEN) rules**.

Example:

```
IF
    Computer does not power on
AND
    Power cable is disconnected

THEN
    Recommend reconnecting or replacing the power cable.
```

## Technologies

- Python 3
- kanren
- JSON

## Installation

Clone the repository:

```bash
git clone git@github.com:tomi3-11/it-trouble-shoot-es.git
```

Move into the project directory:

```bash
cd it-trouble-shoot-es
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it.

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running

After implementation is complete:

```bash
python main.py
```

## Testing

Run the test suite:

```bash
pytest
```

## Repository

GitHub Repository:

git@github.com:tomi3-11/it-trouble-shoot-es.git

## License

This project is developed for academic purposes.
