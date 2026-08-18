r"""
OS-level code to submit the structural relaxation jobs to the cluster using sbatch.
This script will create a "relax" folder in each sample folder, and submit the job to the cluster using the "relax.slurm" script.
"""

from pathlib import Path
import os
import contextlib
import subprocess


@contextlib.contextmanager
def working_directory(path: Path):

    r"""
    credit: https://stackoverflow.com/a/42441759
    context manager to change the working directory to the given path, and change it back to the previous working directory when done
    """

    prev_cwd = Path.cwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(prev_cwd)


def main():

    # we need to resolve the current working directory so we can create symlinks to the "md.slurm" and "md-vasp.py" files in each sample folder
    # symlinks will work poorly if we link to a relative path
    cwd = Path.cwd().resolve()

    for sample_dir in Path("samples").iterdir():

        if not sample_dir.is_dir():
            continue

        # make the relaxation dir and create symlinks to the driver scripts including the venv they need to use
        relaxation_dir = sample_dir / "relax"
        relaxation_dir.mkdir(exist_ok=True, parents=True)

        for file_name in ["relax-vasp.slurm", "relax-vasp.py", "venv"]:

            file_path = sample_dir / file_name
            if file_path.exists():
                file_path.unlink()
            file_path.symlink_to(cwd / file_name)

        # submit the job to the cluster using sbatch
        with working_directory(sample_dir):

            subprocess.run(["sbatch", "relax-vasp.slurm"])


if __name__ == "__main__":

    main()

