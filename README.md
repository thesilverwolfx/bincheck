# Binary Security Analyzer

A lightweight **ELF binary security analysis tool** written in Python.  
It automatically inspects compiled binaries and reports **security mitigations, potential exploit paths, entropy analysis, and risky function usage**.

The goal of this tool is to help with **binary triage, vulnerability analysis, and exploit development preparation**.

---

## Features

The analyzer performs several automated checks on ELF binaries.

### Security Mitigation Detection

Detects common exploit mitigations:

- NX (Non-Executable Stack)
- PIE (Position Independent Executable)
- Stack Canary
- RELRO (No / Partial / Full)
- Architecture detection

Example output:

```
Security Mitigations
--------------------
Architecture : x86-64 (64-bit)
NX           : Enabled
PIE          : Disabled
Stack Canary : Disabled
RELRO        : Partial RELRO
```

---

### Exploit Strategy Suggestions

Based on detected mitigations, the tool suggests possible exploitation strategies.

Example:

```
Exploit Strategy Suggestions
----------------------------
• Stack canary disabled → stack overflow attacks possible
• NX enabled → code injection blocked, consider ROP or ret2libc
• PIE disabled → static code addresses usable
• Partial RELRO → GOT overwrite possible
```

The tool also estimates **exploit difficulty**.

```
Estimated Exploit Difficulty: Medium
```

---

### Dangerous Function Detection

Detects usage of potentially unsafe C functions.

Examples include:

- `gets`
- `strcpy`
- `sprintf`
- `scanf`
- `system`

Example output:

```
Dangerous Functions
-------------------
- gets
- strcpy
```

---

### Interesting String Extraction

Searches for strings that might indicate sensitive functionality.

Examples:

- `/bin/sh`
- `flag`
- `password`
- `admin`
- `secret`

Example output:

```
Interesting Strings
-------------------
/bin/sh
flag
```

---

### Entropy Analysis

Computes **Shannon entropy** for each ELF section.

This helps detect:

- packed binaries
- encrypted payloads
- obfuscated sections

Example output:

```
Entropy Analysis
----------------
.text           entropy=5.82
.data           entropy=3.21
.rodata         entropy=4.07
.upx0           entropy=7.91
```

Sections with entropy above **7.2** are flagged as potentially packed.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/binary-security-analyzer.git
cd binary-security-analyzer
```

Install dependencies:

```bash
pip install pyelftools
```

---

## Usage

Run the analyzer on any ELF binary:

```bash
python analyzer.py <binary>
```

Example:

```bash
python analyzer.py ./vuln
```

---

## Project Structure

```
binary-security-analyzer/
│
├── analyzer.py          # main analysis engine
├── mitigations.py       # mitigation detection
├── entropy.py           # entropy calculation
├── exploit_hints.py     # exploit strategy generator
├── functions.py         # dangerous function detection
├── strings_extract.py   # string analysis
├── utils.py             # helper utilities
└── README.md
```

---

## Example Use Cases

This tool can be useful for:

- Binary exploitation practice
- CTF preparation
- Vulnerability research
- Malware triage
- Reverse engineering

---

## Limitations

- Works only on **ELF binaries**
- Exploit suggestions are heuristic, not guaranteed
- Designed primarily for **Linux binaries**

---

## Future Improvements

Planned enhancements:

- libc detection and ret2libc analysis
- ROP gadget detection
- binary hardening score
- JSON output for automation
- improved packed binary detection
