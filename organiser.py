import argparse

import logging

import pathlib

import shutil

import sys

# Map Directory

FILE_TYPE_MAP={
    "Images":['.jpeg','.jpg','.png','.gif','.svg'],
    "Documents":['.pdf','.docx','.txt','.pptx','.xlsx'],
    "Audio": ['.mp3', '.wav', '.aac'],
    "Video": ['.mp4', '.mov', '.avi', '.mkv'],
    "Archives": ['.zip', '.rar', '.tar', '.gz'],
    "Other":[]
}

# Function to extract the directory also to organise the file

def organize_directory(source_path:pathlib.Path):

    '''scan as dir and orgnaise the file according to their types'''

    logging.info(f"Organizing files in:{source_path}")

    # outer loop check the map dir

    for item in source_path.iterdir():

        if item.is_file():

            file_extension=item.suffix.lower()

            print(f"File Name:{item.name}, Extension :{file_extension}")

            destination_folder_name='Other'

            # inner loop check if file exist in the map dir list

            for category, extensions in FILE_TYPE_MAP.items():
                if file_extension in extensions:
                    destination_folder_name=category
                    break
            destination_dir=source_path / destination_folder_name

            # handles the arleady existed parents folder if not 
            # creates it

            destination_dir.mkdir(parents=True, exist_ok=True)

            # create the full destination file path by joining
            # destination directory

            destination_file_path=destination_dir / item.name

            counter = 1
            while destination_file_path.exists():
           
                logging.warning(f"Conflict: '{destination_file_path}' already exists.")
                
              
                new_filename = f"{item.stem} ({counter}){item.suffix}"
                
                destination_file_path = destination_dir / new_filename
                
              
                counter += 1

            
            try:

                shutil.move(item,destination_file_path)

                logging.info(f"Moved:'{item.name}' -> '{destination_file_path}'")
            except (FileExistsError, PermissionError) as e:

                logging.error(f"Could not move '{item.name}'. Error:{e}")
            except Exception as e:
                logging.error(f"An unexpected error occurred while processing '{item.name}'. Error: {e}")



        pass

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="organising the files by their type")

    parser.add_argument('source_directory',help="The Path to directory  you want to organise")

    args=parser.parse_args()

    # to replace print to logging
    # logging tell the error reports at different level 

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',

        handlers=[
            logging.FileHandler("organizer.log"),

            logging.StreamHandler(sys.stdout)
        ]
    )

    source_path=pathlib.Path(args.source_directory)

    if not source_path.exists() or not source_path.is_dir():
        print(f"Error: The path '{source_path}' does not exits or is not a directory")
        sys.exit(1)

    print(f"organise file in: {source_path}")

    organize_directory(source_path)



