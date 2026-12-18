<div align="center">

# LinkedIn Group Member Scraper

**LinkedIn Group Member Scraper** — Collect LinkedIn group member records using the Apify Actor and export the results to JSON.

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![Apify](https://img.shields.io/badge/Powered%20by-Apify-00C4B3?logo=apify&logoColor=white)
![Output](https://img.shields.io/badge/Output-JSON-brightgreen)

</div>

> **Apify Actor:** [LinkedIn Group Member Scraper](https://apify.com/bhansalisoft/linkedin-group-member-scraper)

## What this project is for

`linkedin-group-member-scraper` is a Python wrapper for the `bhansalisoft/linkedin-group-member-scraper` Apify Actor. Provide a LinkedIn group URL and options such as the member limit and proxy setting. The script starts the Actor, waits for it to finish, retrieves the run's dataset, and saves the returned records to a JSON file.

### Features

- Pass a LinkedIn group URL as a parameter.
- Configure the member `Limit`.
- Enable or disable the Actor's `Run_Last` option.
- Enable or disable Apify Proxy using `proxySettings.useApifyProxy`.
- Wait for the Actor run to finish.
- Retrieve dataset records and export them to a local JSON file.
- Use the scraper from the command line or import it into another Python program.

## Requirements

- Python 3.9 or later
- An Apify account and valid API token
- Access to the [LinkedIn Group Member Scraper Actor](https://apify.com/bhansalisoft/linkedin-group-member-scraper)

## Quick start

Install the dependency:

```bash
pip install apify-client
```

Set your Apify API token as an environment variable.

**Windows Command Prompt**

```cmd
set APIFY_API_TOKEN=YOUR_APIFY_API_TOKEN
```

**Windows PowerShell**

```powershell
$env:APIFY_API_TOKEN="YOUR_APIFY_API_TOKEN"
```

**Linux / macOS**

```bash
export APIFY_API_TOKEN="YOUR_APIFY_API_TOKEN"
```

Run the scraper:

```bash
python linkedin_group_scraper.py --url "https://www.linkedin.com/groups/2153908/" --output members.json
```

## Run from source

```bash
git clone https://github.com/YOUR_USERNAME/linkedin-group-member-scraper.git
cd linkedin-group-member-scraper
pip install -r requirements.txt
python linkedin_group_scraper.py --url "https://www.linkedin.com/groups/2153908/" --limit 500 --output members.json
```

Replace `YOUR_USERNAME` with your GitHub username and use a group URL you are authorized to access.

## Command-line parameters

| Parameter | Required | Default | Description |
|---|---:|---|---|
| `--url` | Yes | — | LinkedIn group URL passed as `Linkedin_Group_URL`. |
| `--limit` | No | `0` | Value passed as `Limit` to the Actor. |
| `--run-last` | No | `False` | Enables `Run_Last` when supplied. |
| `--proxy` | No | `False` | Sets `proxySettings.useApifyProxy` to `True` when supplied. |
| `--output` | No | Generated filename | JSON output file path. |

Example with custom options:

```bash
python linkedin_group_scraper.py \
  --url "https://www.linkedin.com/groups/2153908/" \
  --limit 500 \
  --run-last \
  --proxy \
  --output members.json
```

On Windows Command Prompt, enter the command on one line or replace the backslash line continuations with the appropriate CMD syntax.

## Actor input

The Python wrapper sends input in this format:

```json
{
  "Linkedin_Group_URL": "https://www.linkedin.com/groups/2153908/",
  "Limit": "0",
  "Run_Last": false,
  "proxySettings": {
    "useApifyProxy": false
  }
}
```

The values are populated from the command-line arguments or Python function parameters.

## Use from another Python application

```python
import os
from linkedin_group_scraper import LinkedInGroupScraper

scraper = LinkedInGroupScraper(
    os.environ["APIFY_API_TOKEN"]
)

result = scraper.scrape(
    linkedin_group_url="https://www.linkedin.com/groups/2153908/",
    limit="500",
    run_last=False,
    use_apify_proxy=False,
    output_file="members.json"
)

print("Success:", result["success"])
print("Total records:", result["total_records"])
print("JSON file:", result["output_file"])
```

## Example output

The output is an array of dataset records returned by the Actor. The exact fields depend on the Actor's dataset schema. A sample record may look like this:

```json
[
  {
    "Profile_id": "example-profile-123",
    "fname": "Alex",
    "lname": "Morgan",
    "Profile_link": "https://www.linkedin.com/in/example/",
    "Bio": "Example profile description",
    "Profile_Pic": "",
    "Profile_type": "Member",
    "Group_id": "2153908",
    "Group_url": "https://www.linkedin.com/groups/2153908/"
  }
]
```

This is an illustrative example, not a guarantee of the exact fields or values returned by every Actor run. The scraper preserves the dataset records without renaming their fields.

## Function return value

The `scrape()` method returns a dictionary containing run information, the output file path, and the retrieved records:

```json
{
  "success": true,
  "run_id": "APIFY_RUN_ID",
  "dataset_id": "APIFY_DATASET_ID",
  "total_records": 1,
  "output_file": "/path/to/members.json",
  "data": []
}
```

The script also prints the Apify dataset URL so you can inspect the run's stored results in the Apify Console.

## How it works

1. Reads the Apify API token from the environment or constructor argument.
2. Builds the Actor input from the parameters.
3. Starts `bhansalisoft/linkedin-group-member-scraper` and waits for the run to finish.
4. Reads the run's default dataset ID.
5. Retrieves the dataset items.
6. Writes the records to a UTF-8 JSON file.

## Project structure

```text
linkedin-group-member-scraper/
├── linkedin_group_scraper.py
├── requirements.txt
├── README.md
└── members.json
```

`requirements.txt`:

```text
apify-client
```

## Troubleshooting

**APIFY_API_TOKEN is missing**

Set the `APIFY_API_TOKEN` environment variable in the same terminal session where you run the script.

**Actor run fails**

Open the run in the [Apify Console](https://console.apify.com/) and review its status, input, and logs.

**No dataset ID is returned**

The script raises an error if the Actor response does not contain a default dataset ID. Check the run status and Actor logs.

**The JSON file contains no records**

An empty array means the dataset returned no items. Check the group URL, Actor input, Actor run logs, and your access to the target data.

## Responsible use

Use this tool only for lawful purposes and data you are authorized to access. Review LinkedIn's terms, Apify's terms, applicable privacy and data-protection laws, and your organization's data-handling requirements. Do not use the scraper to access private data or bypass access controls. Secure any personal data collected and use it only for an appropriate, permitted purpose.

## Apify Actor

This project uses the following Actor:

[bhansalisoft/linkedin-group-member-scraper](https://apify.com/bhansalisoft/linkedin-group-member-scraper)

Refer to the Actor page for its current input schema, supported options, output fields, and usage details.

## License

Add the license that applies to this repository. If you choose the MIT License, include the full MIT License text in a `LICENSE` file.
