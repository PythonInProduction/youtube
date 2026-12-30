import sys
from pathlib import Path

if __name__ == "__main__":
    for entry in sys.path:
        print(Path(entry).name)
