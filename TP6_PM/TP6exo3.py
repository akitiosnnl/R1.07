def ajouter_elt(lst=[0, 1, 2], elt=3):
    print("ID de la liste :", id(lst))
    lst.append(elt)
    return lst

print("a) :", ajouter_elt())
print("b) :", ajouter_elt())
print("b) encore :", ajouter_elt())
print("-" * 40)

def ajouter_carac(ch="abc", elt="d"):
    print("ID de ch avant :", id(ch))
    ch = ch + elt
    print("ID de ch après :", id(ch))
    return ch

print("d) :", ajouter_carac())
print("e) :", ajouter_carac())
print("e) encore :", ajouter_carac())
