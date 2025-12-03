# def make_tea():
#     print("boil tea")
#     print("add milk")
#     print("add sugar")
#     print("stir well")
#     print("serve tea")
#     print("enjoy your tea")

# make_tea()

class TeaMaker:
    def __init__(self,flavor):
        self.flavor = flavor

    def serve_tea(self):
        print(f"boil {self.flavor} tea")

cup1 = TeaMaker("Masala")
cup1.serve_tea()


import pandas as pd

df = pd.DataFrame({"name": ["Ravi", "Simran"], "marks": [85, 35]})
passed = df[df["marks"] > 40]
print(passed)