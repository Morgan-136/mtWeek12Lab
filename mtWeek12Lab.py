# Part 1: Bleak library installation and Module import statements
# Installed Bleak via the terminal in PyCharm
import asyncio
from bleak import BleakScanner
from time import strftime, gmtime, sleep


# Part 2: Scanning for Bluetooth Devices
# Function to scan for devices
async def scan_for_devices():
    print("Scanning for Bluetooth devices...")
    devices = await BleakScanner.discover()
    for device in devices:
        print(f"Device Name: {device.name}, Address: {device.address}")
    return devices
# Function test of scan_for_devices function
#asyncio.run(scan_for_devices())
# Does return devices with addresses, but the devices names are showing up as "None" and I was unable to get my phone to show up even though it was paired to my laptop

# Part 3: Checking for known devices
# Create a list of known device addresses
KNOWN_DEVICES = {
    "None" : "02:10:48:0A:55:70" # random device (I believe this may be my speaker) I found during the asyncio.run(scan_for_devices()) call.
}
# Function to check for known devices
async def check_for_known_devices():
    devices = await BleakScanner.discover()
    nearby_known_devices = {}

    for device in devices:
        if device.address in KNOWN_DEVICES.values():
            device_name = [name for name, addr in KNOWN_DEVICES.items() if addr == device.address][0]
            print(f"{device_name} is nearby!")
            nearby_known_devices[device_name] = device.address

    return nearby_known_devices


# Part 4: Logging with shelve
# Set up a shelve database
import shelve

def log_devices(devices):
    with shelve.open( "device_log" ) as db:
        for name, address in devices.items():
            key = name + '_' + address
            formatted_time = strftime( "%Y-%m-%d %H:%M:%S", gmtime())
            if key in db:
                time_list = db[key]
                time_list.append(formatted_time)
                db[key] = time_list
            else:
                db[key] = [formatted_time]
    print( "Logged devices in the shelf database." )
# Combine previously defined functions
async def scan():
    nearby_devices = await check_for_known_devices()
    if nearby_devices:
        log_devices( nearby_devices )
    else:
        print( "No known devices nearby." )

def main():
    while True:
        print("Scanning...")
        asyncio.run( scan() )
        print("sleeping till next loop...")
        sleep(15)

if __name__ == '__main__':
    main()

# Part 5: Verifying the log
# Check the contents of the shelve database
def main():
    while True:
        print("Scanning...")
        asyncio.run( scan() )
        print("sleeping till next loop...")
        sleep(15)
        print("Verifying log...")
        with shelve.open( "device_log" ) as db:
            for name, address in db.items():
                print( f"{name}: {address}" )

if __name__ == '__main__':
    main()

asyncio.run(check_for_known_devices())