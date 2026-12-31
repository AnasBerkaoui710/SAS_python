def prix_course(price,hour):
    if price<0 or hour<0 or hour>23:
        return "error, invalid infos"
    elif hour<6 or hour>=20:
        return price+price*0.5
    else:
        return price


print(prix_course(10,22))