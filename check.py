import requests

BASE_URL = "http://127.0.0.1:8000"

print("PyKV Command-Line Client")
print("Commands:")
print("  SET <key> <value>")
print("  GET <key>")
print("  DELETE <key>")
print("  GETALL")
print("  EXIT")

while True:
    command = input(">> ").strip()

    if not command:
        continue

    parts = command.split()
    action = parts[0].upper()

    try:
        if action == "SET" and len(parts) >= 3:
            key = parts[1]
            value = " ".join(parts[2:])  # supports spaces

            response = requests.post(
                BASE_URL + "/set",
                json={"key": key, "value": value}
            )
            print(response.json())

        elif action == "GET" and len(parts) == 2:
            key = parts[1]
            response = requests.get(
                BASE_URL + "/get/" + key
            )
            print(response.json())

        elif action == "DELETE" and len(parts) == 2:
            key = parts[1]
            response = requests.delete(
                BASE_URL + "/delete/" + key
            )
            print(response.json())

        
        elif action == "GETALL" and len(parts) == 1:
            response = requests.get(
                BASE_URL + "/getall"
            )
            print(response.json())

        elif action == "EXIT":
            print("Exiting client...")
            break

        else:
            print("Invalid command format")

    except Exception as e:
        print("Error:", e)