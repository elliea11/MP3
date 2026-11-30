users = [
    {"name": "Alice", "role": "admin"},
    {"name": "Bob", "role": "user"},
    {"name": "Charlie", "role": "admin"},
    {"name": "David"},
    {"name": "Eve", "role": "moderator"}
]

for user in users: 
    if user.get("role") == "admin":
        print(user["name"])

def say_hello():
    print("Hello!")
say_hello()