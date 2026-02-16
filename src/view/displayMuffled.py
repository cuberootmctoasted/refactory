from src.view.display import display
from random import random

def displayMuffled(s: str, perc: float): 
    newS = ""
    for line in s.split("\n"):
        for word in line.split(" "):
            if len(word) <= 1:
                newS += word + " "
                continue
            willMuffle = random() > perc
            if willMuffle:
                newS += "_" * len(word) + " "
            else:
                newS += word + " "
        newS += "\n"
    display(newS)