#One way of doing it by specifically importing square from the functions module
from functions import square

for i in range (10):
    print(f"The square of {i}, is {square(i)}")


#Another way of doing it by importing the entire functions module then using functon.square to do inside the functions module and select the square function 
import functions

for i in range (10):
    print(f"The square of {i}, is {functions.square(i)}")