import argparse
import pathlib

import shutil

import sys

FILE_TYPE_MAP={
    "Images":['.jpeg','.jpg','.png','.gif','.svg'],
    "Documents":['.pdf','.docx','.txt','.pptx','.xlsx'],
    "Audio": ['.mp3', '.wav', '.aac'],
    "Video": ['.mp4', '.mov', '.avi', '.mkv'],
    "Archives": ['.zip', '.rar', '.tar', '.gz'],
    "Other":[]
}
def organize_directory(source_path:pathlib.Path):

    '''scan as dir and orgnaise the file according to their types'''

    print(f"Organizing files in:{source_path}")

    for item in source_path.iterdir():

        if item.is_file():

            file_extension=item.suffix.lower()

            print(f"File Name:{item.name}, Extension :{file_extension}")

            destination_folder_name='Other'

            for category, extensions in FILE_TYPE_MAP.items():
                if file_extension in extensions:
                    destination_folder_name=category
                    break
        pass

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="organising the files by their type")

    parser.add_argument('source_directory',help="The Path to directory  you want to organise")

    args=parser.parse_args()

    source_path=pathlib.Path(args.source_directory)

    if not source_path.exists() or not source_path.is_dir():
        print(f"Error: The path '{source_path}' does not exits or is not a directory")
        sys.exit(1)

    print(f"organise file in: {source_path}")

    organize_directory(source_path)



