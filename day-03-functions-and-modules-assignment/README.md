# Day 3: Python Functions and Modules

## Topics Covered

- Functions
- Function parameters and return values
- Default arguments
- Keyword arguments
- `*args`
- Multiple return values
- Built-in functions such as `min()`, `max()`, `sum()`, and `sorted()`
- Variable scope
- The `global` keyword
- Custom Python modules
- Importing modules
- Standard library modules such as `random` and `datetime`
- Writing a Python module to a `.py` file

## Exercises

1. Simple Interest Calculator
2. Class Average Using `*args`
3. Analyze Numbers
4. Shared Booking Counter
5. Temperature Report Module

## How to Run

Open the notebook:

```bash
jupyter notebook functions-and-modules-assignment.ipynb
```

Then run the cells in order from top to bottom.

The final exercise creates a separate module called:

```text
temperature_utils.py
```

This module is then imported and used inside the notebook to convert temperatures.

## What I Learned

I learned how to define and use functions in Python, including how to pass parameters and return values. I also learned how default arguments can be used when a value is not provided and how keyword arguments allow specific parameters to be passed by name.

I practiced using `*args` to allow a function to accept any number of arguments. I also learned how a function can return multiple values at once and how built-in functions such as `min()`, `max()`, `sum()`, and `sorted()` can make data processing simpler and cleaner.

I learned more about variable scope and how the `global` keyword can be used when a function needs to modify a variable declared outside of the function. I practiced this by creating a shared booking counter that could be updated and reset through different functions.

Through the final exercise, I learned how to create a custom Python module, save functions inside it, import it into another program, and access its functions and constants. I also practiced using Python's standard library modules, including `random` for generating random values and `datetime` for working with the current date.

## Challenges Faced

One of the slightly challenging excercises of this module was the last excercise when I needed to import a function defined in .py file as a module and using it loop through randomly generated celcius temperatures to get a list of converted Farenheit temperatures. I solved the challenge by using regular for loop instead of list comprehension.