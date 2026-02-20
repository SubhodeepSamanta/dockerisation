import os

def save_name():
    name = input("Enter a name to save: ")
    with open("names.txt", "a") as f:
        f.write(name + "\n")
    print(f"Saved: {name}")

def show_names():
    if not os.path.exists("names.txt"):
        print("No names saved yet.")
        return
    with open("names.txt", "r") as f:
        names = f.readlines()
    if names:
        print("Saved names:")
        for name in names:
            print(name.strip())
    else:
        print("No names saved yet.")

def main():
    while True:
        print("\nChoose an option:")
        print("1. Save name")
        print("2. Show names")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ")
        if choice == "1":
            save_name()
        elif choice == "2":
            show_names()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
