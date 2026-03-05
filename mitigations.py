from utils import run_command


def check_nx(binary):

   # Check if NX (Non-Executable stack) is enabled.
    
    output = run_command(f"readelf -W -l {binary}")

    for line in output.splitlines():
        if "GNU_STACK" in line:
            if "RWE" in line:
                return "Disabled"
            else:
                return "Enabled"

    return "Unknown"


def check_pie(binary):
    
   # Check if PIE is enabled.
   
    output = run_command(f"readelf -W -h {binary}")

    for line in output.splitlines():
        if "Type:" in line:
            if "DYN" in line:
                return "Enabled"
            elif "EXEC" in line:
                return "Disabled"

    return "Unknown"


def check_canary(binary):

    #Check if stack canary is present.
   
    output = run_command(f"objdump -d {binary}")

    if "__stack_chk_fail" in output:
        return "Enabled"

    return "Disabled"


def check_relro(binary):
    #Check RELRO status.
    
    output = run_command(f"readelf -l {binary}")

    if "GNU_RELRO" in output:
        dyn = run_command(f"readelf -d {binary}")

        if "BIND_NOW" in dyn:
            return "Full RELRO"
        else:
            return "Partial RELRO"

    return "No RELRO"

def get_arch(binary):
    out = run_command(f"readelf -W -h {binary}")

    for line in out.splitlines():
        if "Machine:" in line:
            return line.split(":")[1].strip()

    return "Unknown"

check_nx("stack_control")