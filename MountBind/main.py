def print_server_names():
    try:
        with open("servers.txt", "r") as f:
            servers = [line.strip() for line in f if line.strip()]
        if servers:
            print("Server names:")
            for server in servers:
                print(server)
        else:
            print("No server names found in servers.txt.")
    except FileNotFoundError:
        print("servers.txt file not found.")

if __name__ == "__main__":
    print_server_names()
