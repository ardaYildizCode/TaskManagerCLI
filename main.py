import data_storage; storage = data_storage.DataStorage()
import argparse

def main():
    data = storage.pullData()
    print(data)
    print(storage.FILE_PATH)
    print(storage.FILE_PATH.exists())
    
if __name__ == "__main__":
    main()