def create_card(rank:str, suite:str) -> dict:
    v={"2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9, "10":10, "J":11, "Q":12, "K":13, "A":14}
    return {"rank" : rank, "suite" : suite, "value" : v[rank]}
# print(create_card("J","D"))