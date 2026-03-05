import sys
from file_checks import validate_binary
from entropy import analyze_entropy, detect_packed_sections
from mitigations import (
    check_nx,
    check_pie,
    check_canary,
    check_relro,
    get_arch
)

from functions import find_dangerous_functions
from strings_extract import find_interesting_strings
from exploit_hints import generate_exploit_hints, estimate_exploit_difficulty


def analyze(binary):
    try:
        validate_binary(binary)
    except ValueError as e:
        print(f"[!] {e}")
        sys.exit(1)
    print(f"\n[+] Analyzing Binary: {binary}\n")

    # ===============================
    # Mitigation Analysis
    # ===============================

    print("Security Mitigations")
    print("--------------------")

    arch = get_arch(binary)
    nx = check_nx(binary)
    pie = check_pie(binary)
    canary = check_canary(binary)
    relro = check_relro(binary)

    print(f"Architecture : {arch}")
    print(f"NX           : {nx}")
    print(f"PIE          : {pie}")
    print(f"Stack Canary : {canary}")
    print(f"RELRO        : {relro}")

    # ===============================
    # Exploit Suggestions
    # ===============================

    print("\nExploit Strategy Suggestions")
    print("----------------------------")

    hints = generate_exploit_hints(nx, pie, canary, relro)

    if hints:
        for hint in hints:
            print(f"• {hint}")
    else:
        print("No suggestions available")

    difficulty = estimate_exploit_difficulty(nx, pie, canary)

    print(f"\nEstimated Exploit Difficulty: {difficulty}")

    # ===============================
    # Dangerous Functions
    # ===============================

    print("\nDangerous Functions")
    print("-------------------")

    funcs = find_dangerous_functions(binary)

    if funcs:
        for f in funcs:
            print(f"- {f}")
    else:
        print("None found")

    # ===============================
    # Interesting Strings
    # ===============================

    print("\nInteresting Strings")
    print("-------------------")

    strings = find_interesting_strings(binary)

    if strings:
        for s in strings[:10]:
            print(s)
    else:
        print("None found")

    # ===============================
    # Entropy Analysis
    # ===============================

    print("\nEntropy Analysis")
    print("----------------")

    entropy_results = analyze_entropy(binary)

    for r in entropy_results:
        print(f"{r['name']:15} entropy={r['entropy']}")

    suspicious = detect_packed_sections(entropy_results)

    if suspicious:
        print("\nHigh Entropy Sections Detected")
        print("------------------------------")

        for sec in suspicious:
            print(f"{sec['name']} (entropy={sec['entropy']})")


# ===============================
# Entry Point
# ===============================

if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Usage: python analyzer.py <binary>")
        sys.exit(1)

    binary = sys.argv[1]

    analyze(binary)