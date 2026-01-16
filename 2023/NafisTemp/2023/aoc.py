from __future__ import annotations
import os
import re
from aocd import submit
from aocd import get_data

os.environ["AOC_SESSION"] = "53616c7465645f5f67c4d93b32ca7c416bfbd277b0260f1005a98fd809085edeb5542cf4eaf9ce8fb46bbd5632999d13a26c8cfbf52dee50f5a5e0ac6e8094de"

def getInput():
    return get_data()

def a(answer):
    submit(answer)

def readInputRaw(filename: str) -> str:
    with open(filename) as file:
        return file.read()

def readInputLines(filename: str) -> list[str]:
    with open(filename) as file:
        return file.readlines()

def getNumbersFromLine(line: str):
    res = re.findall(r'-?\d+', line)
    return [int(x) for x in res]