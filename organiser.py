import argparse
import pathlib as path

FILE_TYPE_MAP={
    "Images":['.jpeg','.jpg','.png','.gif','.svg'],
    "Documents":['.pdf','.docx','.txt','.pptx','.xlsx'],
    "Audio": ['.mp3', '.wav', '.aac'],
    "Video": ['.mp4', '.mov', '.avi', '.mkv'],
    "Archives": ['.zip', '.rar', '.tar', '.gz'],
    "Other":[]
}

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="organissing the fil by their type")

    parser.add_argument('source_directory',help="The Path to directory  you want to organise")

    args=parser.parse_args()

    print(f"orgainsie file in:{args.source_directory}")

