from pathlib import Path
import subprocess
import sys


def main():
    src = Path(__file__).resolve().parent / 'src'
    for script in sorted(src.glob('[0-9][0-9]_*.py')):
        print(f'\n--- {script.name} ---', flush=True)
        subprocess.run([sys.executable, str(script)], check=True)


if __name__ == '__main__':
    main()
