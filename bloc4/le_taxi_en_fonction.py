def prix_course(price,hour):
    if price<0 or hour<0 or hour>23:
        return "error, invalid infos"
    elif hour<6 or hour>=20:
        return price+price*0.5
    else:
        return price

assert prix_course(10,18) == 10
assert prix_course(10,20) == 15
assert prix_course(10,4) == 15


print(prix_course(10,22))