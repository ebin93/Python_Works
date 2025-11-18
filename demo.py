# Program to print a name n times

# Get input from user
name = input("Enter the name: ")
n = int(input("Enter how many times to print the name: "))

# Print the name n times
if n==0:
        print("Thank you,",name,". Come Back Later")
#if n%2==0:
   # print("")

else:
    for i in range(n):
    
        print(name)