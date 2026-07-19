from bs4 import BeautifulSoup
import json
import csv

# Read HTML File
with open("sample.html", "r", encoding="utf-8") as file:
    soup = BeautifulSoup(file.read(), "html.parser")


# -----------------------------
# Job Title
# -----------------------------
job_title = "Not Found"

title = soup.find("h1")
if title:
    job_title = title.get_text(strip=True)


# -----------------------------
# Company
# -----------------------------
company = "Not Found"

company_tag = soup.find(
    "span",
    class_="text-sm font-semibold text-black"
)

if company_tag:
    company = company_tag.get_text(strip=True)


# -----------------------------
# Default Values
# -----------------------------
salary = "Not Found"
location = "Not Found"
employment_type = "Not Found"
visa_sponsorship = "Not Found"
relocation = "Not Found"


# -----------------------------
# Extract Salary, Location, Employment Type
# -----------------------------
for li in soup.find_all("li"):

    text = li.get_text(" ", strip=True)

    if "$" in text and salary == "Not Found":
        salary = text

    if (
        "San Francisco" in text
        or "Remote" in text
        or "United States" in text
    ) and location == "Not Found":
        location = text

    if (
        "Full Time" in text
        or "Contract"
        or "Part Time"
    ) and employment_type == "Not Found":
        if "Full Time" in text or "Contract" in text or "Part Time" in text:
            employment_type = text


# -----------------------------
# Visa Sponsorship
# -----------------------------
visa_heading = soup.find("span", string="Visa Sponsorship")

if visa_heading:
    visa = visa_heading.find_next("p")

    if visa:
        visa_sponsorship = visa.get_text(strip=True)


# -----------------------------
# Relocation
# -----------------------------
relocation_heading = soup.find("span", string="Relocation")

if relocation_heading:
    relocation = relocation_heading.find_next().get_text(" ", strip=True)


# -----------------------------
# Job Description
# -----------------------------
description = "Not Found"

desc = soup.find("div", id="job-description")

if desc:
    description = desc.get_text("\n", strip=True)


# -----------------------------
# Clean Data
# -----------------------------
location = location.replace("|", "").strip()
employment_type = employment_type.replace("|", "").strip()


# -----------------------------
# Store in Dictionary
# -----------------------------
job_data = {
    "Job Title": job_title,
    "Company": company,
    "Salary": salary,
    "Location": location,
    "Employment Type": employment_type,
    "Visa Sponsorship": visa_sponsorship,
    "Relocation": relocation,
    "Job Description": description
}


# -----------------------------
# Print Output
# -----------------------------
print("=" * 60)

for key, value in job_data.items():
    print(f"{key}: {value}")

print("=" * 60)


# -----------------------------
# Save JSON
# -----------------------------
with open("output.json", "w", encoding="utf-8") as json_file:
    json.dump(job_data, json_file, indent=4, ensure_ascii=False)


# -----------------------------
# Save CSV
# -----------------------------
with open("output.csv", "w", newline="", encoding="utf-8") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(job_data.keys())
    writer.writerow(job_data.values())


print("\nFiles Created Successfully!")
print("output.json")
print("output.csv")