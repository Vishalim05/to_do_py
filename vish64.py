import json
import os
import base64

FILE_NAME = "passwords.json"



def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def encode_password(password):
    return base64.b64encode(password.encode()).decode()

def decode_password(encoded_password):
    return base64.b64decode(encoded_password.encode()).decode()


def add_password(data):
    service = input("Enter Service Name: ").lower()
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    encoded_pw = encode_password(password)

    data[service] = {
        "username": username,
        "password": encoded_pw
    }

    save_data(data)
    print("Password added successfully!")

def view_all(data):
    if not data:
        print(" No passwords stored.")
        return

    for service, details in data.items():
        print(f"\nService: {service}")
        print(f"Username: {details['username']}")
        print(f"Password: {decode_password(details['password'])}")

def search_password(data):
    service = input("Enter Service Name to search: ").lower()

    if service in data:
        details = data[service]
        print(f"\nService: {service}")
        print(f"Username: {details['username']}")
        print(f"Password: {decode_password(details['password'])}")
    else:
        print(" Service not found.")

def delete_password(data):
    service = input("Enter Service Name to delete: ").lower()

    if service in data:
        del data[service]
        save_data(data)
        print("🗑️ Password deleted successfully!")
    else:
        print("Service not found.")


def main():
    data = load_data()

    while True:
        print("\n====== PASSWORD MANAGER ======")
        print("1. Add Password")
        print("2. View All Passwords")
        print("3. Search Password")
        print("4. Delete Password")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_password(data)
        elif choice == "2":
            view_all(data)
        elif choice == "3":
            search_password(data)
        elif choice == "4":
            delete_password(data)
        elif choice == "5":
            print(" Exiting Password Manager. Goodbye!")
            break
        else:
            print(" Invalid choice. Please try again.")



if __name__ == "__main__":
    main()