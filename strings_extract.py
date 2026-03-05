from utils import run_command


interesting_keywords = [
    "flag",
    "password",
    "admin",
    "/bin/sh",
    "secret"
]


def find_interesting_strings(binary):
    
    #Search binary strings for interesting keywords.
    
    output = run_command(f"strings {binary}")

    found = []

    for line in output.splitlines():
        for key in interesting_keywords:
            if key in line:
                found.append(line)

    return found