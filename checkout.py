
cart = {"apple": 0.50, "milk1l": 1.00, "chicken": 4.00, "computer": 100.00}

def checkout(**cart):
    for name,price in cart.items():
        if not isinstance(price,(int,float)):
            print(f"Error {name} does not have a number value. Its value is {str(price)}")
            return False, None, None, None
        else:
            pass
    totalprice = 0
    luxuryitemtax = 0
    listofitems = []
    for name,price in cart.items():
        if price>50:
            price += 5
            luxuryitemtax +=1
        else:
            pass
        totalprice += price
        listofitems.append(name)
    return True, listofitems, totalprice, luxuryitemtax

def printreciept(success,listofitems,totalprice,luxuryitemtax):
    if success:
        print(f"""Your total is {totalprice} 
Luxury item tax has been applied {luxuryitemtax} times
You have bought the following:
{listofitems}""")
    else:
        return

success, listofitems, totalprice, luxuryitemtax = checkout(**cart)
printreciept(success,listofitems,totalprice,luxuryitemtax)
