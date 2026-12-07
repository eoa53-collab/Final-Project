import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--notebook", action="store_true", help="Run notebooks only, without Quarto.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    os.chdir(root)

    for notebook in ["notebooks/cleaning.ipynb", "reports/analysis.ipynb"]:
        subprocess.run([sys.executable, "-m", "nbconvert", "--to", "notebook",
                        "--execute", "--inplace", notebook], check=True)

    if not args.notebook:
        if shutil.which("quarto") is None:
            print("Notebooks completed. Install Quarto to render the report.")
            return
        os.environ["QUARTO_PYTHON"] = sys.executable
        subprocess.run(["quarto", "render", "reports/project.qmd"], check=True)

    print("Project executed successfully.")


if __name__ == "__main__":
    main()
