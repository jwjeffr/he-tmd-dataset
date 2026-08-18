from pathlib import Path
import os
import contextlib
import subprocess


@contextlib.contextmanager
def working_directory(path: Path):

    r"""
    credit: https://stackoverflow.com/a/42441759
    """

    prev_cwd = Path.cwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(prev_cwd)


def main():

    cwd = Path.cwd().resolve()

    for sample_dir in Path("samples").iterdir():

        if not sample_dir.is_dir():
            continue

        relaxation_dir = sample_dir / "relax"
        relaxation_dir.mkdir(exist_ok=True, parents=True)

        for file_name in ["relax-vasp.slurm", "relax-vasp.py", "venv"]:

            file_path = sample_dir / file_name
            if file_path.exists():
                file_path.unlink()
            file_path.symlink_to(cwd / file_name)

        with working_directory(sample_dir):

            subprocess.run(["sbatch", "relax-vasp.slurm"])


if __name__ == "__main__":

    main()

