#Tuples and requirements for event


cities = ['Warsaw', 'Gdansk', 'Wroclaw']

aplicants = [('Nick', 19, 'Warsaw'), ('Michael', 15, 'Gdansk'), ('Emilie', 19, 'Krakow'), ('Craig', 16, 'Bygdosz')]


for aplicant in aplicants:
    if aplicant[1] >= 18 and aplicant[2] in cities:
        print(f"{aplicant[0]} - Passed")


    else:
        if aplicant[1] < 18 and aplicant[2] not in cities:
            print(f"{aplicant[0]} is too young and city is not in the list of participants")

        elif aplicant[1] < 18:
            print(f"{aplicant[0]} is too young")

        elif aplicant[2] not in cities:
            print(f"{aplicant[0]}, your city is not in the list of participants")