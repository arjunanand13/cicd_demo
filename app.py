def calculate_bill(price,quantity):
    return price * quantity

def check_customer(age):
    if age >= 18:
        return "Eligible"
    else:
        return "Not Eligible"
    
def greet_customer(name):
    return f"Hello, {name}!"