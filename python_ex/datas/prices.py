# text: "milk:6.25 ,apple: 14.5"
# discount_dorrstas


def market(text,discount_trashhold=500,discount=0.1) -> dict[str]:
    # print(text,discount_trashhold,discount)
    cart = dict()

    products = [p.strip() for p in text.split(",")]
    # for pr in products:
    #     print(f"{pr=}")

    for prod in products:
        # print(prod)
        # print(type(prod))
        elems = prod.split(":")
        cart[elems[0]] = float(elems[1])
    items = len(cart)
    # print(cart_items)
    total = sum(cart.values())
    # print(f"{total=}")

    if total > discount_trashhold:
        to_pay = total * (1 - discount)
    else:
        to_pay = total
    

    most_item,max_value= "",0

    for k,v in cart.items():
        # print(f"{type(most_expensive)=}")
        if v > max_value:
            most_item,max_value = k,v
        continue
    # print(f"{most_item=}")

    # print(f"items:{items}\n\ntotal:{total}\n\ndiscount:{discount}\n\nto_pay:{to_pay}\n\nmost_expensive:{most_item}\n")

    result = {"items":items, "total":f"{total:.2f}", "discount":f"{discount:.2f}","to_pay":f"{to_pay:.2f}", "most_expensive":most_item}
    return result
# =====================================




    # print(res_d)

print(market(" milk:55, grape:5"))

