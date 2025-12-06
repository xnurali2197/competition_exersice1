print("=== Employment Process ===\n")


documents = input("Did you submit your documents? (yes/no): ").lower()
interview = input("Did you pass the interview? (yes/no): ").lower()
test = input("Did you pass the test? (yes/no): ").lower()

print("\n" + "="*40 + "\n")


if documents == "no":
    print("First, please submit your documents.")

elif documents == "yes" and interview == "no":
    print("You did not pass the interview.")

elif documents == "yes" and interview == "yes" and test == "no":
    print("Your test results are insufficient.")

elif documents == "yes" and interview == "yes" and test == "yes":
    print("You are hired!")

else:
    print("Process is in progress.")
