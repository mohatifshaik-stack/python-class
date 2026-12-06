# records=[("S001","Student A",86),("S002","Student B",90),("S003","Student C",78)]
# with open("students.csv","w") as f:
#     for srn,name,marks in records:
#         f.write(f"{srn},{name},{marks}\n")
# with open("students.csv") as f:
#     for line in f:
#         srn,name,marks=line.strip().split(",")
#         print(f"{name:<8} {srn} {int(marks):>3}")
with open("students.csv", "w") as f:
    f.write("S001,Student A,86\nS002,Student B,90\nS003,Student C,78\n")
with open("students.csv") as f:
    lines=f.readlines()
with open("students.csv", "w") as f:
    for line in lines:
        if line.startswith("S002"):
            line="S002,Student B,95\n"
        f.write(line)
print(open("students.csv").read(),end="")
