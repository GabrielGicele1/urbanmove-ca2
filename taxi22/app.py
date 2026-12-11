from web3 import Web3

import json

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

if w3.is_connected():
    print("Connected to Ganache successfully!")
else:
    print("Connection failed.")

    contract_address = "0xBa9d5938DF36765c27017397B23E16e2E00640fC"

with open("contract_abi.json", "r") as file:
    abi = json.load(file)

contract = w3.eth.contract(
    address=Web3.to_checksum_address(contract_address),
    abi=abi
)

print("Smart contract connected!")
print("Contract address:", contract.address)

passenger = w3.eth.accounts[0]
driver = w3.eth.accounts[1]

def book_taxi():
    fare = float(input("Enter fare in ETH: "))

    tx_hash = contract.functions.bookTaxi(driver).transact({
        "from": passenger,
        "value": w3.to_wei(fare, "ether")
    })

    w3.eth.wait_for_transaction_receipt(tx_hash)
    print("Taxi booked successfully!")


def complete_journey():
    tx_hash = contract.functions.completeJourney().transact({
        "from": driver
    })

    w3.eth.wait_for_transaction_receipt(tx_hash)
    print("Journey completed successfully!")


def confirm_arrival():
    tx_hash = contract.functions.confirmArrival().transact({
        "from": passenger
    })

    w3.eth.wait_for_transaction_receipt(tx_hash)
    print("Arrival confirmed. Payment released!")

def check_status():
    status = contract.functions.status().call()

    statuses = {
        0: "Available",
        1: "Booked",
        2: "Completed",
        3: "Confirmed"
    }

    print("Journey status:", statuses.get(status, "Unknown"))


def check_balances():
    passenger_balance = w3.eth.get_balance(passenger)
    driver_balance = w3.eth.get_balance(driver)
    contract_balance = w3.eth.get_balance(contract.address)

    print("\n===== Account Balances =====")
    print("Passenger:", w3.from_wei(passenger_balance, "ether"), "ETH")
    print("Driver:", w3.from_wei(driver_balance, "ether"), "ETH")
    print("Contract:", w3.from_wei(contract_balance, "ether"), "ETH")


def execute_action(action):
    try:
        action()
    except Exception as error:
        print("Operation failed:", error)

def main():
    while True:
        print("\n===== UrbanMove Taxi Services =====")
        print("1. Book a taxi")
        print("2. Complete journey")
        print("3. Confirm arrival")
        print("4. Check booking status")
        print("5. Check account balances")
        print("6. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            execute_action(book_taxi)

        elif choice == "2":
            execute_action(complete_journey)

        elif choice == "3":
            execute_action(confirm_arrival)

        elif choice == "4":
            execute_action(check_status)

        elif choice == "5":
            execute_action(check_balances)

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()    