import requests
import os
from dotenv import load_dotenv

load_dotenv()

def fetchPuzzleInput():
    input = requests.get("https://adventofcode.com/2026/day/3/input",
                           cookies={"session": os.environ["SESSION"]},
                           headers={"User-Agent": os.environ["USER_AGENT"]}).content.decode("UTF-8").strip()
    return input.split("\n")

def countSquares(map: list):

    squareCount = 0

    for i in range(0, len(map)-1, 1):
        for j in range(0, len(map[i])-1, 1):

            if map[i][j] == ".":
                continue

            possibleSquareSizes = []
            for h in range(j+1, len(map[i]), 1):
                if map[i][h] == "#":
                    possibleSquareSizes.append(h-j+1)

            for size in possibleSquareSizes:
                if (i + size) <= len(map) and (j + size) <= len(map) and map[i+size-1][j] == "#" and map[i+size-1][j+size-1] == "#":
                    squareCount += 1

    return squareCount


def __main__():

    map1 = [["#", "#", "#", "#", "#"],
            ["#", "#", "#", "#", "#"],
            ["#", "#", "#", "#", "#"],
            ["#", "#", "#", "#", "#"],
            ["#", "#", "#", "#", "#"]]

    input = fetchPuzzleInput()
    print(countSquares(input))


__main__()