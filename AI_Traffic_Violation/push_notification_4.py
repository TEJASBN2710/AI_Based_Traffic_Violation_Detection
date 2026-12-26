
from pushbullet import Pushbullet
from datetime import datetime
import json
import os

# Pushbullet Access Tokens
PUSHBULLET_ID_1 = "Your_PushBullet_ID_01"
PUSHBULLET_ID_2 = "Your_PushBullet_ID_02"

# Vehicle and Pushbullet account mapping
VEHICLE_ACCOUNTS = {
    "BRABUS": PUSHBULLET_ID_1,
    "KL 21 AA 7": PUSHBULLET_ID_2
}

# Wallet storage
WALLET_FILE = "wallets.json"

INITIAL_WALLET = 5000
FINE_AMOUNT = 1000


def load_wallets():

    if os.path.exists(WALLET_FILE):
        with open(WALLET_FILE, "r") as file:
            return json.load(file)

    wallets = {
        vehicle: INITIAL_WALLET
        for vehicle in VEHICLE_ACCOUNTS
    }

    save_wallets(wallets)

    return wallets


def save_wallets(wallets):

    with open(WALLET_FILE, "w") as file:
        json.dump(wallets, file, indent=4)


def send_notification(vehicle_number):

    vehicle_number = " ".join(
        vehicle_number.strip().upper().split()
    )

    # Identify vehicle account
    access_token = VEHICLE_ACCOUNTS.get(vehicle_number)

    if not access_token:

        print("Vehicle number not matched.")
        return

    # Load wallet balances
    wallets = load_wallets()

    wallet_balance = wallets.get(
        vehicle_number,
        INITIAL_WALLET
    )

    # Check wallet balance
    if wallet_balance <= 0:

        print("\nWALLET BALANCE ZERO!")
        print("No further notifications will be sent.")
        print("Vehicle:", vehicle_number)

        return

    if wallet_balance < FINE_AMOUNT:

        print("\nInsufficient wallet balance.")
        print("Vehicle:", vehicle_number)
        print("Current balance:", wallet_balance)

        return

    try:

        pb = Pushbullet(access_token)

        # Calculate wallet deduction
        fine_amount = FINE_AMOUNT

        available_balance = wallet_balance - fine_amount

        # Current date and time
        current_datetime = datetime.now().strftime(
            "%d-%m-%Y %I:%M:%S %p"
        )

        title = "🚨 TRAFFIC VIOLATION ALERT!"

        message = (
            "🚨 TRAFFIC VIOLATION DETECTED! 🚨\n\n"

            "Dear Vehicle Owner,\n\n"

            "You have violated the ONE WAY traffic rule.\n\n"

            f"Vehicle Number: {vehicle_number}\n\n"

            "Violation: One Way Rule\n\n"

            f"Date & Time: {current_datetime}\n\n"

            "------- WALLET DETAILS -------\n\n"

            f"Previous Wallet: Rs.{wallet_balance}\n\n"

            f"Fine Amount: Rs.{fine_amount}\n\n"

            f"Available Balance: Rs.{available_balance}\n\n"

            "------------------------------\n\n"

            "Your wallet balance has been updated.\n\n"

            "Please follow traffic rules.\n\n"

            "Drive Safely! 🚗"
        )

        # Send notification
        pb.push_note(title, message)

        # Update wallet only after successful notification
        wallets[vehicle_number] = available_balance

        save_wallets(wallets)

        print("\nNotification sent successfully!")

        print("Vehicle Number:", vehicle_number)
        print("Date & Time:", current_datetime)
        print("Previous Wallet:", wallet_balance)
        print("Fine Amount:", fine_amount)
        print("Available Balance:", available_balance)

        if available_balance == 0:

            print("\nWALLET BALANCE REACHED ZERO!")
            print("Further notifications stopped for this vehicle.")

    except Exception as e:

        print("Pushbullet Error:", e)


if __name__ == "__main__":

    send_notification("BRABUS")
