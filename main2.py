try:
    n1,n2 = eval(input("Enter two numbers separated by a comma:"))
    result = n1/n2
    print(result)

except ZeroDivisionError:
    print("division by zero is an error")
except SyntaxError:
    print("syntax error")
except:
    print("wrong input")
else:
    print("no exception occured")
finally:
    print("this will print no matter what")
          