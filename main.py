import login_lib


def userMenu(PUser: list) -> None:
    
    while True:
        print("User menu:")
        print("1 - View profile")
        print("2 - Change password")
        print("0 - Logout")

        Choice = input("Your choice: ")

        if Choice == "1":
            print(f"Profile ID {PUser[0]} - {PUser[1]}")
        elif Choice == "2":
            print("Not implemented.")
        elif Choice == "0":
            print("Logging out...")
            print()
            break
        else:
            print("Unknown option!")

        print()
    return None


def main() -> None:
    print("Program starting.")
    while True:
        print("Options:")
        print("1 - Login")
        print("2 - Register")
        print("0 - Exit")

        Choice = input("Your choice: ")

        if Choice == "1":
            Username = input("Insert username: ")
            Password = input("Insert password: ")
            if login_lib.login(Username, Password):
                print("Authentication successful!")
                print()
                userMenu(login_lib.viewProfile(Username))
                continue
            print("Authentication failed!")
        
        elif Choice == "2":
            Username = input("Insert username: ")
            Password = input("Insert password: ")
            login_lib.register(Username, Password)
            print("User registration completed!")
        
        elif Choice == "0":
            print("Exiting program.")
            print()
            break
        
        else:
            print("Unknown option!")

        print()

    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
