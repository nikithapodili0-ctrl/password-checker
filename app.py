import re
import hashlib
def check_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if re.search("[A-Z]", password):
        score += 1
    if re.search("[a-z]", password):
        score += 1
    if re.search("[0-9]", password):
        score += 1
    if re.search("[@#$%^&*]", password):
        score += 1
    return score
def breached(password):
    try:
        with open("breached.txt","r") as f:
            data = f.read().splitlines()
    except:
        data = []
    hashed = hashlib.sha1(password.encode()).hexdigest()
    return hashed in data
pwd = input("Enter password: ")
print("Strength Score:", check_strength(pwd), "/5")
if breached(pwd):
    print("⚠ Password found in breach list!")
else:
    print("✅ Not found in breach list")
