import os
import sys
from pathlib import Path


def pip_system_exists() -> bool:
    """Checks if pip is installed and accessible.

    Returns:
        bool: True if pip is installed, False otherwise.
    """
    return os.system("pip --version") == 0


def pip_system_update() -> None:
    """Updates pip to the latest version."""
    os.system("python -m pip install --upgrade pip")


def decorate_function(func):
    def wrapper(*args, **kwargs):
        if not pip_system_exists():
            print("pip is not installed or not accessible. Please install pip and try again.")
            sys.exit(1)
        pip_system_update()
        return func(*args, **kwargs)

    return wrapper


def read_requirements_file(file_path: Path = "requirements.txt") -> list[str]:
    """Reads a requirements file and returns a list of requirements.

    Args:
        file_path (Path, optional): The path to the requirements file. Defaults to "requirements.txt".

    Returns:
        list[str]: A list of requirements.
    """
    with file_path.open() as f:
        return f.read().splitlines()
    return []


@decorate_function
def download_requirements_wheels(requirements: list[str], output_dir: Path = "downloads") -> None:
    """Downloads the wheel files for the given requirements.

    Args:
        requirements (list[str]): A list of package requirements.
        output_dir (Path, optional): The directory to download the wheel files to. Defaults to "downloads".
    """

    output_dir.mkdir(parents=True, exist_ok=True)
    downloaded_file_count = 0
    failed_file_count = 0
    failed_list = []
    for i, req in enumerate(requirements):
        try:
            os.system(f"pip download {req} --dest {output_dir}")
            downloaded_file_count += 1
        except Exception as e:
            failed_file_count += 1
            failed_list.append(req)
            print(f"Error downloading {req}: {e}")

            continue
        print(f"Downloaded {i+1}/{len(requirements)}: {req}")
        print("----------------------")

    print(f"Downloaded {downloaded_file_count} files to {output_dir}")
    print(f"Failed to download {failed_file_count} files.")

    if failed_file_count > 0:
        print("Failed downloads:")
        for failed in failed_list:
            print(f" - {failed}")
        print("Please fix the above issues and try again.")


if __name__ == "__main__":
    if not pip_system_exists():
        print("pip is not installed or not accessible. Please install pip and try again.")
        sys.exit(1)
    req_file = Path("requirements.txt")
    if len(sys.argv) > 1:
        req_file = Path(sys.argv[1])

    requirements = read_requirements_file(req_file)
    if not requirements:
        print(f"No requirements found in {req_file}. Please provide a valid requirements file.")
        sys.exit(1)

    output_directory = Path("downloads")
    if len(sys.argv) > 2:
        output_directory = Path(sys.argv[2])

    download_requirements_wheels(requirements, output_directory)
