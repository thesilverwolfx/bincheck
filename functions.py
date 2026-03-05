from utils import run_command


dangerous_functions = [
    "gets",
    "strcpy",
    "sprintf",
    "scanf",
    "system",
    "memcpy"
]


def find_dangerous_functions(binary):

    #Finds dangerous functions used in the binary.
   
    output = run_command(f"objdump -T {binary}")

    found = []

    for func in dangerous_functions:
        if func in output:
            found.append(func)

    return found