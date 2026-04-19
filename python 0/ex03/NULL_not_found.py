def NULL_not_found(object: any)-> int:
    # print((object))
    if type(object).__name__== "NoneType":
            print(f"Nothing: None {type(object)}")
    elif type(object) == float and object != object:
            print(f"Cheese: nan {type(object)}")
    elif type(object) == int and object == 0:
            print(f"Zero: 0 {type(object)}")
    elif type(object) == str and object == '':
        print(f"Empty: {type(object)}")
    elif type(object) == bool and object == False:
          print(f"Fake: False {type(object)}")
    else:
        print("Type not found")
        return (1)
    return (1)

Nothing = None
Garlic = float("NaN")
Zero= 0
Empty = ''
Fake = False
NULL_not_found(Nothing)
NULL_not_found(Garlic)
NULL_not_found(Zero)
NULL_not_found(Empty)
NULL_not_found(Fake)
print(NULL_not_found("Brian"))