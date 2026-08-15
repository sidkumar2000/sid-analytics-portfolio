from werkzeug.security import generate_password_hash

password = "Admin@123"

hashed_password = generate_password_hash(password)

print("Username: admin")
print("Password:", password)
print("Password Hash:")
print(hashed_password)