import subprocess


def run_command(cmd):
    #Runs a shell command and returns the output as string.
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True
        )
        return result.stdout.strip()
    except Exception as e:
        return f"Error executing command: {e}"