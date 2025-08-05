import pandas as pd

# Load CSV and clean data
def load_data():
    df = pd.read_csv("student-data.csv")

    # Clean Attendance (%)
    df['Attendance'] = df['Attendance'].astype(str).str.replace('%', '').astype(float)

    # Convert marks columns to numeric
    mark_columns = ['Marks 1', 'Marks 2', 'Marks 3', 'Marks 4', 'Marks 5']
    for col in mark_columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Calculate Total and Average Marks
    df['Total Marks'] = df[mark_columns].sum(axis=1)
    df['Average Marks'] = df[mark_columns].mean(axis=1)

    return df

# 1. View all student data
def view_all_students(df):
    print("\nAll Students:")
    print(df)

# 2. Most attentive students (attendance >= 75%)
def most_attentive(df):
    attentive = df[df['Attendance'] >= 75]
    print("\nMost Attentive Students:")
    print(attentive)

# 3. Remove failed students (Attendance < 40% and Avg Marks < 50%)
def remove_failed(df):
    passed = df[~((df['Attendance'] < 40) & (df['Average Marks'] < 50))]
    print("\nAfter Removing Failed Students:")
    print(passed)

# 4. Students with more than 90% average marks
def top_students(df):
    # Show top 5 students based on average marks
    top = df.sort_values(by='Average Marks', ascending=False).head(5)
    print("\nTop 5 Scoring Students:")
    print(top[['Name', 'Average Marks', 'Total Marks']])

# 5. Warning to students below 40% attendance and 50% avg marks
def send_warning(df):
    warn = df[(df['Attendance'] < 40) & (df['Average Marks'] < 50)]
    print("\nWarning to Students:")
    for _, row in warn.iterrows():
        print(f"- Warning to \n {row['Name']}: Your attendance is {row['Attendance']}% and average marks are {row['Average Marks']:.2f}%.\n Please improve your performance regarding these.")

# Main Menu
def main():
    df = load_data()
    while True:
        print("""
        STUDENT MANAGEMENT SYSTEM
        1. View All Students
        2. View Most Attentive Students
        3. Remove Failed Students
        4. View Top Scoring Students
        5. Send Warning to Low Performers
        6. Exit
        """)
        choice = input("Enter your choice (1-6): ")

        match choice:
            case '1': view_all_students(df)
            case '2': most_attentive(df)
            case '3': remove_failed(df)
            case '4': top_students(df)
            case '5': send_warning(df)
            case '6': print("Exiting... Bye!"); break
            case _: print("Invalid choice. Please select any from 1-6.")

main()