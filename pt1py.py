import os

print(os.getcwd())
print(os.listdir("."))
os.makedirs("ml_practice/data", exist_ok=True)
os.makedirs("ml_practice/outputs", exist_ok=True)
print(os.listdir("ml_practice"))
def check_file(filepath):
    if os.path.exists(filepath):
        print(f"Found: {filepath}")
        print(f"Size: {os.path.getsize(filepath)} bytes")
    else:
        print(f"Missing: {filepath}")

check_file("Salaries.csv")
check_file("nonexistent.csv")
path = os.path.join(os.getcwd(), "Salaries.csv")
print("Full path:", path)
print("Directory:", os.path.dirname(path))
print("Filename:", os.path.basename(path))
print("Extension:", os.path.splitext(path)[1])
csv_files = [f for f in os.listdir(".") if f.endswith(".csv")]
print(csv_files)
check_file("/Users/pranish/Downloads/Salaries.csv")
