"""Check that the AI laboratory environment is ready.

Run inside the activated .venv:  python src/environment_check.py
"""

import sys

REQUIRED = (3, 14)


def main() -> None:
    problems = []

    version = sys.version_info
    print(f"Python {version.major}.{version.minor}.{version.micro}  ({sys.executable})")
    if (version.major, version.minor) != REQUIRED:
        problems.append(
            f"Python {REQUIRED[0]}.{REQUIRED[1]} is the course standard, but this is "
            f"{version.major}.{version.minor}. Recreate .venv with: py -V:3.14 -m venv .venv"
        )

    if sys.prefix == sys.base_prefix:
        problems.append("You are not inside a virtual environment. Activate .venv first.")

    packages = {}
    for name in ("numpy", "pandas", "matplotlib", "seaborn", "sklearn", "dotenv"):
        try:
            module = __import__(name)
            packages[name] = getattr(module, "__version__", "installed")
        except ImportError:
            problems.append(f"Package '{name}' is missing. Run: python -m pip install -r requirements.txt")

    for name, ver in packages.items():
        print(f"  {name:<11} {ver}")

    if problems:
        print("\nNot ready yet:")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)

    print("\nAI laboratory environment is ready.")


if __name__ == "__main__":
    main()
