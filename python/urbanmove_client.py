
import json
from pathlib import Path
from web3 import Web3

# Connect to the local Ganache blockchain
ganache_url = "http://127.0.0.1:7545"
web3 = Web3(Web3.HTTPProvider(ganache_url))

if not web3.is_connected():
    print("Error: Could not connect to Ganache.")
    exit()

print("Connected to Ganache successfully!")
print("Network ID:", web3.net.version)

# Load the smart contract ABI
project_folder = Path(__file__).resolve().parent.parent
abi_path = project_folder / "abi" / "UrbanMoveTaxi.json"

with open(abi_path, "r") as abi_file:
    contract_abi = json.load(abi_file)

# UrbanMoveTaxi contract deployed on Ganache
contract_address = Web3.to_checksum_address(
    "0x3500c145b3bf4f7f4315392626b071b04AF23986"
)

contract = web3.eth.contract(
    address=contract_address,
    abi=contract_abi
)

# Display the next booking ID
next_id = contract.functions.nextBookingId().call()
print("Next booking ID:", next_id)

# Read a booking from the blockchain
booking_id = int(input("Enter a booking ID to check: "))

booking = contract.functions.bookings(booking_id).call()

if booking[0] == 0:
    print("Booking does not exist.")
else:
    statuses = ["Requested", "Accepted", "Completed", "Cancelled"]

    print("\nBooking Details")
    print("-------------------------")
    print("Booking ID:", booking[0])
    print("Passenger:", booking[1])
    print("Driver:", booking[2])
    print("Fare (ETH):", Web3.from_wei(booking[3], "ether"))
    print("Status:", statuses[booking[4]])
