import os
from elftools.elf.elffile import ELFFile


def validate_binary(path):
    
    #Validate that the input is an ELF executable or shared object.
  

    # Check file exists
    if not os.path.isfile(path):
        raise ValueError(f"File not found: {path}")

    try:
        with open(path, "rb") as f:
            elf = ELFFile(f)

            elf_type = elf.header["e_type"]

            # ET_EXEC = executable
            # ET_DYN = shared object (PIE binaries)
            if elf_type not in ("ET_EXEC", "ET_DYN"):
                raise ValueError("File is ELF but not an executable")

    except Exception:
        raise ValueError("File is not a valid ELF binary")