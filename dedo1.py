import json
import datetime

# File to store member data
DATA_FILE = "members.json"


# Load existing members from file
def load_members():
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


# Save members to file
def save_members(members):
    with open(DATA_FILE, "w") as f:
        json.dump(members, f, indent=4)


# Display all members
def view_members(members):
    if not members:
        print("\nNo members registered yet.\n")
        return
    print("\n--- Registered Members ---")
    for m in members:
        print(f"Name: {m['name']}, Age: {m['age']}, Plan: {m['plan']}, Joined: {m['join_date']}")
    print("--------------------------\n")


# Register a new member
def register_member(members):
    print("\n--- New Member Registration ---")
    name = input("Enter member name: ").strip()
    age = int(input("Enter age: "))
    print("\nAvailable Plans:")
    print("1. Basic ($30/month)")
    print("2. Standard ($50/month)")
    print("3. Premium ($80/month)")
    plan_choice = input("Choose plan (1/2/3): ")

    plan_dict = {"1": "Basic", "2": "Standard", "3": "Premium"}
    plan = plan_dict.get(plan_choice, "Basic")

    member = {
        "name": name,
        "age": age,
        "plan": plan,
        "join_date": datetime.date.today().isoformat()
    }

    members.append(member)
    save_members(members)
    print(f"\n✅ {name} has been registered successfully under the {plan} plan!\n")


# Main menu
def main():
    members = load_members()
    while True:
        print("🏋️ Welcome to the Gym Membership System 🏋️")
        print("1. Register New Member")
        print("2. View Members")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            register_member(members)
        elif choice == "2":
            view_members(members)
        elif choice == "3":
            print("Goodbye! Stay fit 💪")
            break
        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
