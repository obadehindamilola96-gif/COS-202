def calculate_cgpa():
    print("=== PERSONAL POCKET CGPA CALCULATOR (PPC) ===")
    
    try:
        num_courses = int(input("Enter the number of courses offered: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    total_credit_units = 0
    total_weighted_points = 0

    print("\nEnter details for each course:")
    for i in range(1, num_courses + 1):
        print(f"\n--- Course {i} ---")
        
        try:
            credit_unit = int(input("Enter Credit Units (e.g., 2, 3, 4): "))
            score = float(input("Enter Score obtained (0 - 100): "))
        except ValueError:
            print("Invalid input. Skipping this course entry. Restart the program to try again.")
            continue

        # Selection control statement for grading scale (Standard Nigerian 5-point scale)
        if score >= 70 and score <= 100:
            grade_point = 5
            grade = 'A'
        elif score >= 60 and score < 70:
            grade_point = 4
            grade = 'B'
        elif score >= 50 and score < 60:
            grade_point = 3
            grade = 'C'
        elif score >= 45 and score < 50:
            grade_point = 2
            grade = 'D'
        elif score >= 40 and score < 45:
            grade_point = 1
            grade = 'E'
        elif score >= 0 and score < 40:
            grade_point = 0
            grade = 'F'
        else:
            print("Score out of range (0-100). Defaulting to 0 grade points.")
            grade_point = 0
            grade = 'F'

        print(f"Grade: {grade} | Grade Point: {grade_point}")
        
        total_credit_units += credit_unit
        total_weighted_points += (credit_unit * grade_point)

    # Calculate final CGPA
    if total_credit_units == 0:
        print("\nNo valid credit units recorded. Cannot calculate CGPA.")
    else:
        cgpa = total_weighted_points / total_credit_units
        print("\n=======================================")
        print(f"Total Credit Units Registered: {total_credit_units}")
        print(f"Total Weighted Points: {total_weighted_points}")
        print(f"YOUR FINAL CGPA: {cgpa:.2f}")
        print("=======================================")

if __name__ == "__main__":
    calculate_cgpa()