
##Using filter() – Strings having length greater than 5


words = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

result = list(filter(lambda x: len(x) > 5, words))

print("Strings:", result)