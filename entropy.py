import math
from collections import Counter
from elftools.elf.elffile import ELFFile

def analyze_entropy(binary):
    
    #Calculate entropy for each ELF section.
  

    results = []

    with open(binary, "rb") as f:
        elf = ELFFile(f)

        for section in elf.iter_sections():
            data = section.data()

            if len(data) == 0:
                continue

            entropy = shannon_entropy(data)

            results.append({
                "name": section.name,
                "size": len(data),
                "entropy": round(entropy, 3)
            })

    return results


def shannon_entropy(data):
    
    #Calculate Shannon entropy of byte data.
    
    if not data:
        return 0

    byte_counts = Counter(data)
    data_len = len(data)

    entropy = 0

    for count in byte_counts.values():
        p_x = count / data_len
        entropy -= p_x * math.log2(p_x)

    return entropy

def detect_packed_sections(results):
    suspicious = []

    for section in results:
        if section["entropy"] > 7.2:
            suspicious.append(section)

    return suspicious


