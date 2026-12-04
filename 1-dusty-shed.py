import requests
import os
from dotenv import load_dotenv
import sys

load_dotenv()

def fetchPuzzleInput():
    content = requests.get("https://adventofcode.com/2026/day/1/input",
                       cookies={"session": os.environ["SESSION"]},
                       headers={"User-Agent": os.environ["USER_AGENT"]}).content

    content = content.splitlines()
    for i in range(0, len(content)-1, 1):
        content[i] = int(content[i])

    return content

def part1(ids: list):
    first = -1
    second = -1
    third = -1
    firstCount = 0

    top = []
    for i in range(0, 3, 1):
        maxOccurrence = 0
        topNumber = ids[0]
        for j in range(0, len(ids)-1, 1):
            if ids[j] in top:
                continue
            if ids.count(ids[j]) > maxOccurrence:
                maxOccurrence = ids.count(ids[j])
                topNumber = ids[j]
        top.append(topNumber)

    print(top[0] * top[1] * top[2])

def part2(ids: list):
    first = -1
    second = -1
    third = -1
    firstCount = 0

    least = []
    for i in range(0, 3, 1):
        minOccurrence = sys.maxsize
        number = ids[0]
        for j in range(0, len(ids)-1, 1):
            if ids[j] in least:
                continue
            if ids.count(ids[j]) < minOccurrence:
                minOccurrence = ids.count(ids[j])
                number = ids[j]
        least.append(number)

    print(least[0] * least[1] * least[2])


def __main__():

    ids = fetchPuzzleInput()

    part1(ids)
    part2(ids)


__main__()