from random import randint
v={"2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9, "10":10, "J":11, "Q":12, "K":13, "A":14}

def create_card(rank:str, suite:str) -> dict:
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
    
def create_deck() -> list[dict]:
    all_card = []
    for i in "H", "C", "D", "S":
        for j in v :
            all_card.append(create_card(j,i))
    return all_card
# print(create_deck())

def shuffle(deck: list[dict]) -> list[dict]:
    for i in range(1000):
        while(True):
            index_1 = randint(0, len(deck))
            index_2 = randint(0, len(deck))
            if(index_1 != index_2):
                break
        tmp_card = deck[index_1]
        deck[index_1] = deck[index_2]
        deck[index_2] = tmp_card
        return deck
# print(shuffle(create_deck()))