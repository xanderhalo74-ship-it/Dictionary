dict = {1: "apples", 2: "grapes", 3: "watermelon", 4: "oranges"}
dict = {"Name": "Aima", 1: [2,3,4]}
dict = {"Name": "Jack", "Age": 21}
print(dict)
print(dict['Name'])
dict["age"] = 57
print(dict)
print("Address:", dict.get("address"))
dict.clear()
print(dict)