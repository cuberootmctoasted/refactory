from glob import glob
from os import rename

def getContentsNotes():
    dict = {}
    for fileDir in glob(f"notes/*"):
        fileName = fileDir.split("/").pop()
        dict[fileName] = []
        with open(fileDir, "r", encoding="utf-8") as file:
            content = ""
            for line in file:
                if line.strip() == ";;":
                    dict[fileName].append(content.strip())
                    content = ""
                else:
                    content += line + "\n"
            if len(content) > 0:
                dict[fileName].append(content.strip())
    return dict

def cleanNotes():
    for fileDir in glob(f"notes/*"):
        fileName = fileDir.split("/").pop()
        rename(fileDir, f"~notes/{fileName.split("\\")[-1]}")