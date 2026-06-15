import argparse

import json

import logging

import pathlib

import shutil

import sys

from tqdm import tqdm

# Map Directory


def load_config(config_path: pathlib.Path):
    """Loads the organisation rules from a json cofig file"""
    try:

        with open(config_path, "r") as config_file:

            config_data = json.load(config_file)

            return config_data
    except FileNotFoundError:
        logging.error(f"Configuration file not found a :{config_path}")
        logging.error("please make sure config.json exits in the same dir as script")

        sys.exit(1)
    except json.JSONDecodeError as e:

        logging.error(f"Error prasing the configuration file:{config_path}")
        logging.error(
            f"The file contains invalid JSON. please enter correct extensions"
        )

        sys.exit(1)


def process_file(
    file_path: pathlib.Path,
    source_path: pathlib.Path,
    file_type_map: dict,
    dry_run: bool,
):
    """
    Processes a single file: determines its destination, and moves it or simulates the move.

    Args:
        file_path (pathlib.Path): The path to the file to be processed.
        source_path (pathlib.Path): The root directory where organization is happening.
        file_type_map (dict): The dictionary of organization rules.
        dry_run (bool): If True, simulate the file move; otherwise, perform it.
    """
    file_extension = file_path.suffix

    # Determine the destination folder name based on the file extension.
    destination_folder_name = "Other"
    for category, extensions in file_type_map.items():
        if file_extension in extensions:
            destination_folder_name = category
            break

    destination_dir = source_path / destination_folder_name

    # This is the core action block, deciding whether to simulate or execute.
    if dry_run:
        destination_file_path = destination_dir / file_path.name
        logging.info(
            f"[DRY RUN] Would move '{file_path.name}' -> '{destination_file_path}'"
        )
    else:
        # Create the destination directory if it doesn't exist.
        destination_dir.mkdir(parents=True, exist_ok=True)

        # Handle potential filename conflicts before moving.
        destination_file_path = destination_dir / file_path.name
        counter = 1
        while destination_file_path.exists():
            logging.warning(f"Conflict: '{destination_file_path}' already exists.")
            new_filename = f"{file_path.stem} ({counter}){file_path.suffix}"
            destination_file_path = destination_dir / new_filename
            counter += 1

        # Move the file and handle potential errors.
        try:
            shutil.move(file_path, destination_file_path)
            logging.info(f"Moved: '{file_path.name}' -> '{destination_file_path}'")
        except PermissionError as e:
            logging.error(f"Could not move '{file_path.name}'. Error: {e}")
        except Exception as e:
            logging.error(
                f"An unexpected error occurred while moving '{file_path.name}'.Error: {e}"
            )


# Function to extract the directory also to organise the file


def organize_directory(source_path: pathlib.Path, dry_run: bool, file_type_map: dict):
    """scan as dir and orgnaise the file according to their types"""

    logging.info(f"Organizing files in:{source_path}")

    if dry_run:
        logging.info("--- DRY RUN MODE ENABLED: No files will be moved. ---")

    else:
        logging.warning("--- LIVE RUN ENABLED : File system changes will be made. ---")

    files_to_process = [item for item in source_path.iterdir() if item.is_file()]
    # outer loop check the map dir

    for item in tqdm(files_to_process, desc="Organizing Files"):

        file_extension = item.suffix.lower()
        # print(f"File Name:{item.name}, Extension :{file_extension}")
        destination_folder_name = "Other"
        # inner loop check if file exist in the map dir list
        for category, extensions in file_type_map.items():
            if file_extension in extensions:
                destination_folder_name = category
                break
        destination_dir = source_path / destination_folder_name
        if dry_run:
            destination_file_path = destination_dir / item.name

            logging.info(
                f"[DRY RUN] Would move '{item.name}' -> '{destination_file_path}'"
            )
        # handles the arleady existed parents folder if not
        # creates it
        else:
            destination_dir.mkdir(parents=True, exist_ok=True)
            # create the full destination file path by joining
            # destination directory
            destination_file_path = destination_dir / item.name
        counter = 1
        while destination_file_path.exists():

            logging.warning(f"Conflict: '{destination_file_path}' already exists.")

            new_filename = f"{item.stem} ({counter}){item.suffix}"

            destination_file_path = destination_dir / new_filename

            counter += 1

        try:
            shutil.move(item, destination_file_path)
            logging.info(f"Moved:'{item.name}' -> '{destination_file_path}'")
        except (FileExistsError, PermissionError) as e:
            logging.error(f"Could not move '{item.name}'. Error:{e}")
        except Exception as e:
            logging.error(
                f"An unexpected error occurred while processing '{item.name}'. Error: {e}"
            )

    pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="organising the files by their type")

    parser.add_argument(
        "source_directory", help="The Path to directory  you want to organise"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simulate the organization without moving files.",
    )

    args = parser.parse_args()

    # to replace print to logging
    # logging tell the error reports at different level

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("organizer.log"),
            logging.StreamHandler(sys.stdout),
        ],
    )

    config_file_path = pathlib.Path(__file__).parent / "config.json"

    file_type_map_from_config = load_config(config_file_path)

    source_path = pathlib.Path(args.source_directory)

    if not source_path.is_dir():
        logging.error(
            f"Error: The provided path '{source_path}' is not a valid directory."
        )
        sys.exit(1)

    # --- HIGHLIGHTED CHANGE: Function Call Update ---
    # We now pass the value of the dry_run flag into the function.
    organize_directory(source_path, args.dry_run, file_type_map_from_config)
