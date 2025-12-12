def shutdown(command):
    if command == "yes":
        return "Shutting down..."
    elif command == "no":
        return "Shutdown cancelled."
    else:
        return "Invalid input."

# Example use:
user_input = input("Do you want to shut down? (yes/no): ")
print(shutdown(user_input))
