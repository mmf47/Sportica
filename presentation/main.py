
from logic.AuthService import AuthService
from logic.CourtService import CourtService
from logic.AvailabilityService import AvailabilityService

from data.CourtOwner import CourtOwner


# Initialize system services
auth = AuthService()
court_service = CourtService()
availability = AvailabilityService()


def main():

    while True:

        print("\n===== SPORTICA =====")
        print("1. Sign up")
        print("2. Verify account")
        print("3. Log in")
        print("4. Add court")
        print("5. View available times")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":

            name = input("Name: ")
            email = input("Email: ")
            password = input("Password: ")

            result = auth.signUp(name, email, password)
            print(result)

        elif choice == "2":

            email = input("Email: ")
            code = input("Verification code: ")

            print(auth.verifyAccount(email, code))

        elif choice == "3":

            email = input("Email: ")
            password = input("Password: ")

            result = auth.login(email, password)

            if isinstance(result, str):
                print(result)
            else:
                print("Welcome", result.name)

        elif choice == "4":

            print("Enter court information")

            owner_id = input("Owner ID: ")
            owner_name = input("Owner name: ")

            owner = CourtOwner(owner_id, owner_name)

            court_id = input("Court ID: ")
            court_name = input("Court name: ")
            location = input("Location: ")
            price = float(input("Hourly price: "))
            proof = input("Ownership proof: ")

            result = court_service.addCourt(
                owner,
                court_id,
                court_name,
                location,
                price,
                proof
            )

            print(result)

            if result == "Court added successfully.":

                times = [
                    "09:00 - 10:00",
                    "10:00 - 11:00",
                    "11:00 - 12:00",
                    "12:00 - 13:00"
                ]

                availability.registerCourt(court_id, times)

        elif choice == "5":

            court_id = input("Enter court ID: ")

            result = availability.getAvailableTimes(court_id)

            if isinstance(result, list):
                print("\nAvailable booking times:")

                for time in result:
                    print("-", time)
            else:
                print(result)

        elif choice == "6":

            print("Thank you for using Sportica!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
