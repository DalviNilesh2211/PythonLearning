age = int(input("Enter your age: "))
experience = int(input("Enter years of experience: "))
masters = input("Do you have a Master's degree? (yes/no): ").lower()

if (21 <= age <= 35) and (experience >= 2 or masters == "yes"):
    print("✅ You are eligible for the job")
else:
    print("❌ Sorry, you are not eligible")
