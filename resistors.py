def label(colors):
    color= {"black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4, "green": 5, "blue": 6, "violet": 7, "grey": 8, "white": 9}

    result=""
    coloring= list(colors)
    for i in range(2):
        result= result+ str(color[coloring[i]])
    if len(coloring)>=3:
        exponen= int(color[coloring[2]])
        result= int(result)*(10**exponen)
        modifier=""
        if result>=1000000000:
            modifier="giga"
            result= result/1000000000
        elif result>=1000000:
            modifier="mega"
            result= result/1000000
        elif result>=1000:
            modifier="kilo"
            result= result/1000
        else:
            result=result
    else:
        result=result
        modifier=""
    result=int(result)
    return f"{result} {modifier}ohms"

resistor= input("Enter the colors of the resistor bands separated by spaces: ").lower().split()
print(label(resistor))