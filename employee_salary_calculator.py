
# Employee Salary Calculator

answer = "yes"

while answer == "yes":

    # Collect employee information
    while True:
        employee_name = input("Enter employee name: ").strip()

        if employee_name:
            break
        else:
            print("Employee name cannot be empty. Please try again.")

    while True:
        try:
            basic_salary = float(input("Enter basic salary: "))

            if basic_salary <= 0:
                print("Basic salary must be greater than zero.")
            else:
                break

        except ValueError:
            print("Error: Please enter a valid number.")

    while True:
        try:
            allowance = float(input("Enter allowance: "))

            if allowance < 0:
                print("Allowance cannot be negative.")
            else:
                break

        except ValueError:
            print("Error: Please enter a valid number.")

    # Calculate total monthly earnings
    total_earnings = basic_salary + allowance

    # Determine salary category and bonus
    if total_earnings < 50000:
        salary_category = "Low"
        bonus = 2000

    elif total_earnings <= 100000:
        salary_category = "Medium"
        bonus = 5000

    else:
        salary_category = "High"
        bonus = 10000

    # Calculate final earnings
    final_earnings = total_earnings + bonus

    # Calculate annual earnings
    annual_earnings = final_earnings * 12

    # Display employee information
    print("\n" + "=" * 40)
    print("       EMPLOYEE SALARY REPORT")
    print("=" * 40)

    print("Employee Name:", employee_name)
    print(f"Total Monthly Earnings: ₦{total_earnings:,.2f}")
    print("Salary Category:", salary_category)
    print(f"Bonus: ₦{bonus:,.2f}")
    print(f"Final Monthly Earnings: ₦{final_earnings:,.2f}")
    print(f"Estimated Annual Earnings: ₦{annual_earnings:,.2f}")

    print("=" * 40)

    while True:
        answer = input("Do you want to calculate another employee? (yes/no): ").strip().lower()

        if answer == "yes" or answer == "no":
            break
        else:
            print("Invalid response. Please enter yes or no.")

print("\nThank you for using the Employee Salary Calculator!")

