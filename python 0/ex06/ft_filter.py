
def ft_filter(function, iterable,/):
    """filter(function or None, iterable) --> filter object\n
Return an iterator yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true."""
    if function is None:
        result = [item for item in iterable if item]
    else:
        result = [item for item in iterable if function(item)]
    return iter(result)

    

# print(ft_filter.__doc__)
# print()
# print((ft_filter(None,[1,2,3])))
# print()
# print((filter(None,[1,2,3])))

