from typing import Optional             # gain access to the Optional[X] type hint


def checked_access(L:list[int], idx:int) -> Optional[int]:
    test = idx >= 0 and idx < len(L)    # What is the value of test on each call? For checked_access([1, 0, 1], 9: test = False; For checked_access([1, 0, 1], 2): test = True
    if test:                            # What is this check preventing? This check is preventing the program from crashing with an IndexError when trying to access a list index that doesn't exist.
        return L[idx]
    else:
        return None


first = checked_access([1, 0, 1], 9)     # What is the value of first? first = None
second = checked_access([1, 0, 1], 2)    # What is the value of second? second = 1

print()


def length_sum(L:list[str]) -> int:
    if len(L) > 2:
        result = len(L[0]) + len(L[1]) + len(L[2])    # For which call below is this statement evaluated
    elif len(L) > 1:                                  #   and what are the values being added? It is evaluated when the list has 3 or more elements → It adds the lengths of first 3 strings
        result = len(L[0]) + len(L[1])                # For which call below is this statement evaluated
    elif len(L) > 0:                                  #   and what are the values being added? It is evaluated when the list has exactly 2 elements → Adds the lengths of the first 2 strings
        result = len(L[0])                            # For which call below is this statement evaluated
    else:                                             # and what are the values being added? It is evaluated when the list has exactly 1 element → Adds length of the first string
        result = 0
    return result


first = length_sum(["this", "is", "the", "first", "call"])
second = length_sum(["second call"])
third = length_sum(["another", "call"])
print()