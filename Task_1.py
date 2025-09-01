import pandas as pd

# READING OF RESULTS.CSV FILE
df = pd.read_csv('results.csv')

# IDENTIFYING SUUBJECT LIST
subjects = ["Math", "Physics", "Computer"]

#CALCULATING TOTAL MARKS OF STUDENT
df["Total_Marks"] =df[subjects].sum(axis=1)

#CACULATING PERCENTAGE OF STUDENT
df["Percentage"] = (df["Total_Marks"] / len(subjects)).round(2)

# FUNCTION TO CALCULATE GARDE OF STUDENT
def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(get_grade)

#SORTING THE RESULTS BY HIGHEST PERCENTAGE TO LOWEST PERCENTAGE
top5 = df.sort_values(by="Percentage", ascending=False).head(5)

#DISPLAYING THE TOP 5 STUDENTS
print("Top 5 Sudents")
print(top5)

#SAVING THE PROCESSED DATA INTO  FINAL_RESULTS.CSV FILE
df.to_csv("final_results.csv", index=False) 