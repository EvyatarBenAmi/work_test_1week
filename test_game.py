def create_card(rank:str, suite:str) -> dict:
    v={"2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9, "10":10, "J":11, "Q":12, "K":13, "A":14}
    return {"rank" : rank, "suite" : suite, "value" : v[rank]}
# print(create_card("J","D"))


def compare_cards(p1_card: dict, p2_card: dict) -> str:

    if p1_card["value"] > p2_card["value"] :
        return "p1"
    elif p2_card["value"] > p1_card["value"] :
        return "p2" 
    elif p1_card["value"] == p2_card["value"] :
        return "WAR"
# print(compare_cards({"rank" : 2, "value" : 3} ,{"rank" : 2, "value" : 2 }))
    
