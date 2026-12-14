MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

profit=0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def i_r_s(o_i):

    for item in o_i:
        if o_i[item] > resources[item]:
            print(f"sorry there is not enough {item}")
            return False
    return True

def p_c():
    print("please insert coins")
    total = int(input("how many quarters? ")) * 0.25
    total += int(input("how many dimes? ")) * 0.10
    total += int(input("how many nickles? ")) * 0.05
    total += int(input("how many pennies? ")) * 0.01
    return total

def i_transaction(m_r, d_c):
    if m_r >= d_c:
        change= round(m_r - d_c, 2)
        print(f"here is the change ${change}")
        global profit
        profit += d_c

        return True
    else:
        print("Not enough money")
        return False

def m_coffe(d_n, o_i):
    for item in o_i:
        resources[item] -= o_i[item]
    print(f"here is ur drink {d_n} ")

is_on=True

while True:
    c=input("what would you like ? (espresso / latte / cappuccino): ")
    if c == "off":
        is_on = False
    elif c == "report":
        print(f"Water:{resources['water']} ml")
        print(f"Milk: {resources['milk']} ml")
        print(f"Coffee{resources['coffee']}: g")
        print(f"Money: ${profit}")
    else:
         drink =MENU[c]
         if i_r_s(drink["ingredients"]):
             pay=p_c()
             if i_transaction(pay,drink["cost"]):
                 m_coffe(c, drink["ingredients"])


         # print(drink)


