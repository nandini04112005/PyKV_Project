def recover(store, filename="data.aof"):
    try:
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split()
                if not parts:
                    continue

                if parts[0] == "SET":
                    key = parts[1]
                    value = " ".join(parts[2:])
                    store.set(key, value)

                elif parts[0] == "DELETE":
                    key = parts[1]
                    store.delete(key)

    except FileNotFoundError:
        pass
