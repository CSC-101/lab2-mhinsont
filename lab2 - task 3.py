def smallest(n:float, m:float) -> float:
    if n < m:
        return n             # For which calls below is this statement evaluated? return n only runs when n < m. In smallest (3,2) and smallest (2,2), n less than m is false, so return n never gets executed.
    else:
        return m

first = smallest(3, 2)       # What is the value of first?  The value of the first is 2.
second = smallest(2, 2)      # What is the value of second? Is this a reasonable result? Why or why not? The value of the second is 2; Yes this makes sense because the function is meant to return the smaller number. In this case they are both 2, so returning m works just fine.
print()


def function2(a:int, b:int, c:int) -> int:
    if a > b and a > c:
        return a - b             # In general, when will a call to this function evaluate this statement? return a - b runs when a is greater than both b and c → a is the largest
    elif b > c:
        return b + c             # In general, when will a call to this function evaluate this statement? return b + c runs when a is not the largest, but b is greater than c.
    else:
        return 2 * c             # In general, when will a call to this function evaluate this statement? return 2 * c runs when a is not the largest and b is not greater than c


answer1 = function2(3, 2, 1)     # What is the value of answer1? answer1 = 1
answer2 = function2(2, 3, 1)     # What is the value of answer2? answer2 = 4
answer3 = function2(2, 1, 3)     # What is the value of answer3? answer3 = 6
print()