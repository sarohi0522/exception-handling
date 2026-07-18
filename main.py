try:
    n = int(input("Enter a number: "))
    print(n)
except ValueError as ex:
    print("exception occcured:", ex)