#!/bin/bash
# The device from the terminal: any program can use the Cove SDK with `cove call <method> [JSON]`,
# which prints JSON (read it with jq). Shows the battery, network and language, then a notification.
# Asks for: permission to show notifications (the first time).

info=$(cove call device.deviceInfo.getInfo) || exit 1
model=$(jq -r '.model + " with " + .systemName + " " + .systemVersion' <<<"$info")
battery=$(jq -r 'if .batteryLevel < 0 then "unknown" else "\(.batteryLevel * 100 | round)% (\(.batteryState))" end' <<<"$info")
network=$(cove call device.network.getStatus | jq -r 'if .connected then "online over \(.type)" else "offline" end')
language=$(cove call device.locale.getAll | jq -r .preferredLanguage)

echo "$model"
echo "Battery: $battery"
echo "Network: $network"
echo "Language: $language"
echo "Methods that work here: $(cove methods | grep -vc '(') (cove methods lists them all)"

if [ "$(cove call extension.notification.getStatus | jq -r .)" = denied ]; then
	echo "Notifications are off for Cove. Turn them on in Settings › Apps › Cove › Notifications."
else
	cove notify "Battery: $battery" "Sent from a bash script in Cove" && echo "Sent a notification."
fi
