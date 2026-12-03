def ajouter_elt(lst, elt):
    lst.append(elt)
    return lst

lst1 = [0, 1, 2]
lst2 = [ajouter_elt(lst1 ,len(lst1))]

print(f"la liste1 ({lst1}) et de type {type(lst1)} et son id est {id(lst1)}")
print(f"la liste2 ({lst2}) et de type {type(lst2)} et son id est {id(lst2)}")
