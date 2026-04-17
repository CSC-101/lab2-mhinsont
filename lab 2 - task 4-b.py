def surprising(L:list[str], other:str) -> list[str]:
    L.append(other.upper())
    return L


words = ["this", "is", "confusing", "code."]
first = surprising(words, "Avoid")
second = surprising(words, "such.")
         # What is the value of words at this point? The value of words at this point is [“this”, “is”, “confusing”, “code.”, “AVOID”] because append( ) changes the original list.
         # What are the values of first and second at this point?  Values of the first → [“this”, “is”, “confusing”, “code.”, “AVOID”] - this is the list after the first call ended. Valued of the second → [“this”, “is”, “confusing”, “code.”, “AVOID”, “SUCH.”] - list after the second call added “SUCH.”
         # What happened? surprising( ) keeps adding to the same list every time you call. First and second are not separate copies. → They’re just pointing to the same list , which keeps getting longer.
print()