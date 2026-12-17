#Recursion when the funtion call by its Self

from operator import index


def show(n):
    if (n == 0):
        return
    else:
        print(n)
    show(n-1)
    show(8)

#factorial of a number using recursion

def fac(n):
    if (n == 1 or n == 0):
        return 1
    else:
        return n*fac(n-1)
print(fac(8))
    
#Sum of n natural numbers using recursion
def cal_sum(n):
    if(n == 0):
        return 0
    else:
        return n+cal_sum(n-1)
print(cal_sum(5))

#Recursive ele to print all ele of a list
fruits = ["Mango","Apple""Banana" , "Mango" , "Grapes"]
def print_list(items , index ):
    if index == len(items):
        return
    print(items[index],end = " ")
    print_list(items , index + 1 )
    
print_list(fruits , 0)

