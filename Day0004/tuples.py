### Tuples
# Tuples is a list but can not be changed unliked array
# Tuples is also unchangable, we can not add or remove items


# We could use tuples to make sure it's value wont change
days = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)

# These will all result in error

# Adding Value
days.append("Mon")

# Removing Value
days.remove("Tuesday")

# Changing Value
days[0] = "MonMon"