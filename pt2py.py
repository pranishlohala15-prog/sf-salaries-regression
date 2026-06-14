import os
print(os.getcwd())
print(os.listdir())
os.makedirs("ml_practice2/data", exist_ok=True)
os.makedirs("ml_prpactice2/output", exist_ok=True)
print(os.listdir("ml_practice2"))

