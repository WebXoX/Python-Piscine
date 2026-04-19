ft_list = ["Hello", "tata!"]
# A Python list is an ordered, mutable sequence.
# Internally, lists are stored as dynamic arrays.
# This means:
# Each element is stored in a contiguous block of memory.
# The list keeps track of its length and the memory allocated.
# When you add elements and the allocated space runsout, Python
# allocates a larger block and copies the elements over
# (this is called resizing).

ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

ft_list[1] = 'World!'
ft_tuple = ('Hello', 'United Arab Emirates!')
ft_set.remove("tutu!")  # Remove the old value
ft_set.add("Abu Dhabi!")
ft_dict["Hello"] = "42Abu Dhabi!"
print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
