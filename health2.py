import csv
file = open("Patients.csv")
reader=csv.DictReader(file)
total = 0
count = 0
ID_numb=0
rejected=0
Highest = 0
top_name=""
high_report= open("High_heart_rate_report.txt", "w")
low_report = open("Low_Heart_rate_report.txt", "w")
normal_report = open("Normal_Heart_Rate_Report.txt", "w")
for row in reader:
    ID_numb = ID_numb + 1
    anon = "P" + str(ID_numb)
    if int(row["heart_rate"]) > 250:
        print("Invalid data", anon)
        rejected=rejected+1
        continue
    if row["age"] == "":
        print("Missing age:", anon)
        rejected=rejected+1
        continue
    total = total + int(row["heart_rate"])
    count = count + 1
    if int(row["heart_rate"]) > Highest:
        Highest = int(row["heart_rate"])
        top_name = anon
    if int(row["heart_rate"])> 100:
        print("High heart rate:", anon)
        high_report.write(anon + "\n")
    elif int(row["heart_rate"]) < 60:
        print("Low Heart rate:", anon)
        low_report.write(anon + "\n")
    else:
        print("Normal heart rate:", anon)
        normal_report.write(anon + "\n")
print("Average:", round(total/count, 1))
high_report.close()
low_report.close()
normal_report.close()
print("Highest", top_name, Highest)
print("Rejected:", rejected)
Summary = open("Summary_Report.txt", "w")
Summary.write("rejected:" + str(rejected) + "\n")
Summary.write("Checked:" + str(count) + "\n")
Summary.write("Average:" + str(round(total/count, 1)) + "\n")
Summary.close