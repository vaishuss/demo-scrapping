# demo-scrapping

# Wellfound Job Extractor

This project extracts job details from a saved Wellfound job listing HTML file using Python and BeautifulSoup.

## Files

### 1. `sample.html`
- Contains the saved HTML source of a Wellfound job listing.
- Used as the input file for the scraper.

### 2. `wellfoundJobExtractor.py`
- Python script that parses the HTML file.
- Extracts:
  - Job Title
  - Company Name
  - Salary
  - Location
  - Employment Type
  - Visa Sponsorship
  - Relocation
  - Job Description
- Saves the extracted data in both JSON and CSV formats.

### 3. `output.json`
- Stores the extracted job information in JSON format.
- Useful for APIs, applications, and structured data processing.

### 4. `output.csv`
- Stores the extracted job information in CSV format.
- Useful for opening in Microsoft Excel, Google Sheets, or other spreadsheet software.

## Requirements

Install BeautifulSoup before running the script:

```bash
pip install beautifulsoup4
```

## Run the Script

```bash
python wellfoundJobExtractor.py
```

After successful execution, the script generates:

- `output.json`
- `output.csv`

containing the extracted job details.
