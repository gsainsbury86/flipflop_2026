import os
import pathlib

import numpy as np
import requests
from matplotlib import pyplot as plt
from matplotlib.colors import ListedColormap


def download_input(year, day):
    filename = f"inputs/day_{str(day).zfill(2)}_input.txt"

    if os.path.exists(filename):
        cached_input = pathlib.Path(filename).read_bytes()
        if b"you must be logged in" not in cached_input.lower():
            return

    url = f"https://flipflop.slome.org/{year}/{day}/input"
    cookie = pathlib.Path("cookie.txt").read_text().strip()
    if not cookie:
        raise ValueError("cookie.txt is empty; add a valid cookie for flipflop.slome.org.")

    response = requests.get(url, headers={"Cookie": cookie}, timeout=30)
    response.raise_for_status()
    content = response.content
    if b"you must be logged in" in content.lower():
        raise RuntimeError(
            "The server rejected the cookie. Make sure cookie.txt contains a current "
            "cookie for flipflop.slome.org, not a cookie from another site."
        )

    pathlib.Path("inputs").mkdir(parents=True, exist_ok=True)
    pathlib.Path(filename).write_bytes(content)


def read_input(day, test=False):
    with open(
            f"inputs/day_{str(day).zfill(2)}_{'test_' if test else ''}input.txt"
        ) as file:
        aoc = file.read()

    lines = [
        x.strip()
        for x in aoc.splitlines()
    ]

    # if "" in lines:
    #     end = lines.index("")
    #
    #     G = [[x for x in line.strip()] for line in lines[:end]]
    #     lines = lines[end + 1 :]
    #
    # else:
    G = [[x for x in line.strip()] for line in lines]

    R = len(G)
    C = len(G[0])

    print(f"{lines[:5]=}")
    print(f"{R=}, {C=}")

    return aoc, lines, G, R, C


dir_dict = {"^": (-1, 0), ">": (0, 1), "v": (1, 0), "<": (0, -1)}
dirs = [x for x in dir_dict.values()]


def print_grid(G):
    for r, row in enumerate(G):
        str_row = ""
        for c, cell in enumerate(row):
            str_row += str(cell)
        print(str_row)
    print(*"\n")


def rotate_grid(inp):
    N = len(inp)
    M = len(inp[0])
    outp = [[] for x in range(M)]
    for i in reversed(range(N)):
        for j in range(M):
            outp[j].append(inp[i][j])
    return outp


def flip_grid_horizontal(inp):
    N = len(inp)
    M = len(inp[0])
    outp = [[] for x in range(N)]
    for i in range(N):
        for j in reversed(range(M)):
            outp[i].append(inp[i][j])
    return outp


def flip_grid_vertical(inp):
    N = len(inp)
    M = len(inp[0])
    outp = [[] for x in range(N)]
    for i in reversed(range(N)):
        for j in range(M):
            outp[N - 1 - i].append(inp[i][j])
    return outp


def display_image(G):
    Y = len(G)
    X = len(G[0])

    char_dict = {".": 1, "#": 2, "O": 3, "@": 4}

    unique_chars = set(cell for row in G for cell in row)
    for char in unique_chars:
        if char not in char_dict:
            raise ValueError(f"Character '{char}' not found in char_dict.")

    arr = np.zeros((Y, X))

    use_dict = isinstance(G[0][0], str)

    for r, row in enumerate(G):
        for c, cell in enumerate(row):
            if use_dict:
                arr[r][c] = char_dict[cell]
            else:
                arr[r][c] = cell

    cmap = ListedColormap(["black", "white", "red", "blue", "green"])

    plt.imshow(arr, cmap=cmap, interpolation="nearest")
    plt.colorbar(ticks=range(len(char_dict) + 1), label="Character Mapping")
    plt.clim(0, len(char_dict))
    plt.show()
