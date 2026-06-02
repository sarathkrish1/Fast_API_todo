from storage.data import users

class AuthService:

    @staticmethod
    def register(username: str, password: str):

        if username in users:

            return {
                "message": "User already exists"
            }

        users[username] = password

        return {
            "message": "Registration successful"
        }

    @staticmethod
    def login(username: str, password: str):

        if username in users and users[username] == password:

            return {
                "message": "Login successful"
            }

        return {
            "message": "Invalid credentials"
        }