def send_exchange_request(student, other_student):

    print("\n===== SEND EXCHANGE REQUEST =====")
    print("Your Name:", student["name"])
    print("Partner Name:", other_student["name"])

    choice = input("Do you want to send request? (yes/no): ")

    if choice.lower() == "yes":

        request = {
            "from_id": student["id"],
            "from_name": student["name"],
            "status": "Pending"
        }

        other_student["requests"].append(request)

        print("Exchange request sent successfully!")

    else:
        print("Request cancelled.")


from colorama import Fore, Style


def view_requests(student):

    print(Fore.CYAN + "\n===== MY EXCHANGE REQUESTS =====")

    if len(student["requests"]) == 0:

        print(Fore.YELLOW + "No exchange requests found.")
        return

    for request in student["requests"]:

        print(Fore.GREEN + "\n📩 Exchange Request")

        print(Fore.WHITE + "From Student ID: " + Fore.CYAN + request["from_id"])

        print(Fore.WHITE + "From Student Name: " + Fore.CYAN + request["from_name"])

        if request["status"] == "Pending":
            print(Fore.WHITE + "Status: " + Fore.YELLOW + request["status"])

        elif request["status"] == "Accepted":
            print(Fore.WHITE + "Status: " + Fore.GREEN + request["status"])

        elif request["status"] == "Rejected":
            print(Fore.WHITE + "Status: " + Fore.RED + request["status"])

        print(Fore.CYAN + "-" * 35)

def respond_to_request(student):

    print(Fore.CYAN + "\n===== RESPOND TO REQUEST =====")

    if len(student["requests"]) == 0:

        print(Fore.YELLOW + "No exchange requests found.")
        return

    for request in student["requests"]:
        print(Fore.WHITE + "\nFrom Student ID: " + Fore.CYAN + request["from_id"])
        print(Fore.WHITE + "From Student Name: " + Fore.CYAN + request["from_name"])
        print(Fore.WHITE + "Status: " + Fore.YELLOW + request["status"])

        if request["status"] == "Pending":

            print(Fore.GREEN + "\n1. Accept")
            print(Fore.RED + "2. Reject")

            choice = input(Fore.WHITE + "Enter choice: ")

            if choice == "1":

                request["status"] = "Accepted"

                print(Fore.GREEN + "\nRequest accepted successfully!")

            elif choice == "2":

                request["status"] = "Rejected"

                print(Fore.RED + "\nRequest rejected.")
            else:
                print(Fore.YELLOW + "Invalid choice!")
        else:
            print(Fore.WHITE + "This request has already been processed.")