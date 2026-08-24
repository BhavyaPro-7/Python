# default Agruments = A default value for certain parameters
#                     defualt is used when that argument is ommited
#                     makes your fuctions more flexible, reduces # of arguments
#                     1. Positional, 2. Default,   3. Keyword,           4. Arbitrary
#                        name,       price = 100,  hello(title = "")    


# Arbitrary arguments-------------------

# *args     =   Allows user to pass multiple non key arguments - tuple()
# **kwargs  =   Allows user to pass multiple keyword-arguments - dictionary{}``
#               * unpacking operator



#ARGS --
def add(*args):
    # print(type(args))    
    total= 0
    for arg in args:
        total +=arg
    return total
print(add(1,2,3)) # now it adds all the nuimbers 1,2,3 this is an important feature to note!!


def display_name(*args):
    for arg in args:
        print(arg, end=" ")
display_name("Bhavya", "Pradeep", "Kothari")

#KWARGS -- 

def print_address(**kwagrs):
    for key,value in kwagrs.items():
        print(f"\n{key} : {value}")
print_address(state="Maharashtra",city="Mumbai",town="Malad",street="dafftary road", car = "Range Rover") 