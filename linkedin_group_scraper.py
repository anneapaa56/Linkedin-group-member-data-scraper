
import os
import json
import argparse
from datetime import datetime
from apify_client import ApifyClient


class LinkedInGroupScraper:

    def __init__(self, api_token):
        self.client = ApifyClient(api_token)
        self.actor_id = "bhansalisoft/linkedin-group-member-scraper"

    def scrape(
        self,
        linkedin_group_url,
        limit="0",
        run_last=False,
        use_apify_proxy=False,
        output_file=None
    ):

        # Prepare Actor input
        run_input = {
            "Linkedin_Group_URL": linkedin_group_url,
            "Limit": str(limit),
            "Run_Last": run_last,
            "proxySettings": {
                "useApifyProxy": use_apify_proxy
            }
        }

        print("Starting LinkedIn Group Member Scraper...")

        # Execute Actor
        run = self.client.actor(self.actor_id).call(
            run_input=run_input
        )

        if not run:
            raise Exception("Apify Actor execution failed.")

        dataset_id = run.get("defaultDatasetId")

        if not dataset_id:
            raise Exception("Dataset ID not found.")

        print("Run ID:", run.get("id"))
        print("Dataset ID:", dataset_id)

        print(
            "Dataset URL:",
            f"https://console.apify.com/storage/datasets/{dataset_id}"
        )

        # Fetch all dataset records
        results = list(
            self.client.dataset(dataset_id).iterate_items()
        )

        # Generate output filename
        if not output_file:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"linkedin_group_members_{timestamp}.json"

        # Save results to JSON
        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(
                results,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("Total Records:", len(results))
        print("JSON Saved:", os.path.abspath(output_file))

        return {
            "success": True,
            "run_id": run.get("id"),
            "dataset_id": dataset_id,
            "total_records": len(results),
            "output_file": os.path.abspath(output_file),
            "data": results
        }


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="LinkedIn Group Member Scraper"
    )

    parser.add_argument("--url", required=True)
    parser.add_argument("--limit", default="0")
    parser.add_argument("--run-last", action="store_true")
    parser.add_argument(
        "--proxy",
        action="store_true",
        help="Enable Apify proxy"
    )
    parser.add_argument("--output", default=None)

    args = parser.parse_args()

    API_TOKEN = os.getenv("APIFY_API_TOKEN")

    if not API_TOKEN:
        raise ValueError(
            "Please set APIFY_API_TOKEN environment variable."
        )

    scraper = LinkedInGroupScraper(API_TOKEN)

    response = scraper.scrape(
        linkedin_group_url=args.url,
        limit=args.limit,
        run_last=args.run_last,
        use_apify_proxy=args.proxy,
        output_file=args.output
    )

    print("\nScraping Completed!")
