import hashlib
import getpass
class PasswordSecurity:
    """
    Handles password strength validation and hashing.
    """

    @staticmethod
    def hash_password(password):
        """
        Hash the password using SHA-256.
        """
        return hashlib.sha256(password.encode()).hexdigest()

    @staticmethod
    def check_strength(password):
        """
        Validate password strength based on security rules.
        """
        if len(password) < 8:
            return False, "Password must be at least 8 characters long."
        if not any(char.isupper() for char in password):
            return False, "Password must contain at least one uppercase letter."
        if not any(char.islower() for char in password):
            return False, "Password must contain at least one lowercase letter."
        if not any(char.isdigit() for char in password):
            return False, "Password must contain at least one number."
        return True, "Strong password."

class User:
    """
    Represents a system user.
    """

    def __init__(self, username, hashed_password):
        self.username = username
        self.hashed_password = hashed_password
        
        

class AuthenticationSystem: 
    """
    Manages user registration and authentication.
    """

    def __init__(self):
        self.users = {}

    def register(self):
        """
        Register a new user.
        Password is VISIBLE during registration.
        """
        username = input("Enter username: ")

        if username in self.users:
            print(" Username already exists.")
            return

        password = input("Create password (visible): ")

        valid, message = PasswordSecurity.check_strength(password)
        if not valid:
            print(f" {message}")
            return

        hashed_password = PasswordSecurity.hash_password(password)
        self.users[username] = User(username, hashed_password)

        print(" Registration successful!")

    def login(self):
        """
        Authenticate an existing user.
        Password is HIDDEN during login.
        """
        username = input("Enter username: ")

        if username not in self.users:
            print(" User does not exist.")
            return

        password = getpass.getpass("Enter password (hidden): ")

        hashed_input = PasswordSecurity.hash_password(password)

        if hashed_input == self.users[username].hashed_password:
            print("Login successful. Access granted.")
        else:
            print(" Incorrect password. Access denied.")


def main():
    auth_system = AuthenticationSystem()

    while True:
        print("\n--- Authentication System ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            auth_system.register()
        elif choice == "2":
            auth_system.login()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print(" Invalid choice.")


if __name__ == "__main__":
    main()
