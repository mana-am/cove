# Hello, device: reads the model, battery, network and language, taps the device (haptics)
# and says hello out loud. Also counts how many Cove SDK methods work on this device.
# Asks for no permission.
import cove

info = cove.device.device_info.get_info()
network = cove.device.network.get_status()
locale = cove.device.locale.get_all()

print(f"{info['model']} with {info['systemName']} {info['systemVersion']}")
if info["batteryLevel"] >= 0:
    battery = round(info["batteryLevel"] * 100)
    low_power = ", Low Power Mode" if info["isLowPowerMode"] else ""
    print(f"Battery: {battery}% ({info['batteryState']}{low_power})")
else:
    battery = None
    print("Battery: unknown here")
print("Dark mode:", "on" if info["isDarkMode"] else "off")
print(f"Screen: {info['screenWidth']:.0f} x {info['screenHeight']:.0f} points")
print("Online:", f"yes, over {network['type']}" if network["connected"] else "no")
print(f"Language: {locale['preferredLanguage']}, region {locale['region']}, time zone {locale['timezone']['identifier']}")

capabilities = cove.app.capabilities.get()
working = [name for name, method in capabilities["methods"].items() if method["available"]]
print(f"{len(working)} of {len(capabilities['methods'])} Cove SDK methods work here right now.")

cove.device.haptics.impact(style="medium")   # iPad has no haptics: nothing to feel, no error
if battery is None:
    cove.speak(text="Hello from Cove!")
else:
    cove.speak(text=f"Hello from Cove! Your battery is at {battery} percent.")
cove.device.haptics.notification(type="success")
