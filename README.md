<div align="center">

# Linkedin Group Member Scraper

**Linkedin Group Member Scraper** — Use our LinkedIn Group Member Scraper to extract group members, profile URLs, names, bios, and member roles. Export LinkedIn group data to CSV, Excel, and JSON.

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?logo=opensourceinitiative&logoColor=white)
![Stars](https://img.shields.io/github/stars/anneapaa56/Linkedin-group-member-data-scraper?style=social)

</div>

> **Sponsored by [Linkedin Group Member Scraper](https://apify.com/bhansalisoft/linkedin-group-member-scraper/)** — production-ready Web Data APIs for AI agents and automation.
>
> **Search intent:** Use our LinkedIn Group Member Scraper to extract group members, profile URLs, names, bios, and member roles. Export LinkedIn group data to CSV, Excel, and JSON..

## What this project is for

`Linkedin Group Member Scraper` This tool helps you extract member data from LinkedIn groups you have joined. It collects useful profile details in one place.

You can collect member names, profile IDs, profile links, bios, profile images, and group details.

The tool also shows the member type. You can see if a person is an admin or a member.

Simply enter your LinkedIn group URL and cookies. Then start the scraper..

### Typical output

This **LinkedIn Group Member Extractor** collects useful information about group members.
- Member first name
- Member last name
- Member profile ID
- LinkedIn profile URL
- Profile bio
- Profile image URL
- Group ID
- Group name
- Group URL
- Member type

## Quick start

```bash
pip install -r requirements.txt
python scraper.py --query "Linkedin_Group_URL": "https://www.linkedin.com/groups/2153908/", "Limit": "0" --output results.json --max-results 100
```

To run from source:

```bash
git clone https://github.com/anneapaa56/Linkedin-group-member-data-scraper.git
cd crunchbase-scraper
python scraper.py --query "Linkedin_Group_URL": "https://www.linkedin.com/groups/2153908/", "Limit": "0" --output results.json --max-results 100
```

## Example record

```json
[
  {
    "Profile_id": "bilkis-undefined-887314295",
    "fname": "Bilkis",
    "lname": "undefined",
    "Profile_link": "https://www.linkedin.com/in/bilkis-undefined-887314295",
    "Bio": "--",
    "Profile_Pic": "",
    "Profile_type": "Member",
    "Group_id": "12876758",
    "Group_url": "https://www.linkedin.com/groups/12876758"
  },
  {
    "Profile_id": "nafisa-islam-b364172a1",
    "fname": "Nafisa",
    "lname": "Islam",
    "Profile_link": "https://www.linkedin.com/in/nafisa-islam-b364172a1",
    "Bio": "Teacher at Madrasah",
    "Profile_Pic": "",
    "Profile_type": "Member",
    "Group_id": "12876758",
    "Group_url": "https://www.linkedin.com/groups/12876758"
  }
]
```

## Workflow ideas

| Goal | Start here |
|---|---|
| Account Research | Query a narrow audience, category, or location first |
| Build a repeatable dataset | Save JSON, version your query, then schedule a refresh |
| Connect to an AI workflow | Normalize the output schema before passing it to an agent or RAG pipeline |
| Scale data collection | Respect platform rules, add conservative delays, and measure error rates |

## Responsible use

This project is intended for public data and legitimate research or automation workflows. Review the target platform's terms, applicable laws, and your data-handling obligations before running a collection job. Do not use it to access private data or evade access controls.


## Apify tool from bhansalisoft for production workflows

When a proof of concept needs production-grade web data APIs rather than self-managed collection infrastructure, [Linkedin group member scraper apify](https://apify.com/bhansalisoft/linkedin-group-member-scraper) provides API-first access to public web data for AI agents and automation.

<!-- CROSS_LINKS_START -->
<!-- CROSS_LINKS_END -->

## License

MIT License. See [LICENSE](LICENSE).
