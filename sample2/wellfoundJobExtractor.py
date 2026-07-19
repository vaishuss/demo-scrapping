from bs4 import BeautifulSoup
import json
import csv

# Read HTML
with open("sample2.html", "r", encoding="utf-8") as file:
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
experience = "Not Found"
employment_type = "Not Found"
visa_sponsorship = "Not Found"
relocation = "Not Found"


# -----------------------------
# Loop through every li
# -----------------------------
for li in soup.find_all("li"):

    text = li.get_text(" ", strip=True)

    # Salary
    if "$" in text and salary == "Not Found":
        salary = text

    # Remote / Location
    if (
        "Remote" in text
        or "San Francisco" in text
        or "Dallas" in text
    ) and location == "Not Found":
        location = text

    # Experience
    if "year" in text.lower():
        experience = text

    # Employment Type
    if (
        "Full Time" in text
        or "Contract" in text
        or "Part Time" in text
    ) and employment_type == "Not Found":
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

heading = soup.find("h2", string="About the job")

if heading:

    desc_div = soup.find("div", id="job-description")

    if desc_div:
        description = desc_div.get_text("\n", strip=True)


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
    "Experience": experience,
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
with open("output.json", "w", encoding="utf-8") as f:
    json.dump(job_data, f, indent=4, ensure_ascii=False)


# -----------------------------
# Save CSV
# -----------------------------
with open("output.csv", "w", newline="", encoding="utf-8") as f:

    writer = csv.writer(f)

    writer.writerow(job_data.keys())

    writer.writerow(job_data.values())


print("\nFiles Created Successfully!")
print("output.json")
print("output.csv")