from typing import Iterable, Callable, List, Tuple
from math import sqrt

def anyElement(iterable: Iterable, func: Callable) -> bool:
    """Finds if any element evaluates to true in iterable

    Args:
        iterable (Iterable): Object to search through
        func (Callable): Condition to be checked throughout iterable

    Returns:
        bool: True if any element that evaluates func to True is present else False
    """
    return True if len([x for x in iterable if func(x)]) else False

def getMinimumEntropy(tiles: List) -> Tuple[int, int]:
    leastEntropy = None
    leastIndex = len(tiles) // 2
    for i, t in enumerate(tiles): # Get first non-collapsed tile in tiles
        if not t.collapsed:
            leastEntropy = t
            leastIndex = i

    for i in range(len(tiles)):
        tile = tiles[i]
        if len(tile.states) < len(leastEntropy.states) and not tile.collapsed:
            leastEntropy = tile
            leastIndex = i

    i = int(leastIndex // sqrt(len(tiles)))
    j = int(leastIndex % sqrt(len(tiles)))
    return i, j

def intersect(arr1: List, arr2: List) -> List:
    return [x for x in arr1 if x in arr2]

def flatten(arr: List[List]):
    return [x for row in arr for x in row]