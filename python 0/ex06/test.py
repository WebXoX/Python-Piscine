import ft_filter as ft_filter
def iseven(var):
    if var % 2==0:
        return True
    return False
         
print(list(filter(iseven,[1,2])))
print(ft_filter.ft_filter.__doc__)
print(filter.__doc__)

if ft_filter.ft_filter.__doc__ == filter.__doc__:
    print("ft_filter has the same docstring as filter")
    