import dlt
import requests

URL = "https://api.github.com/repos/dlt-hub/dlt/issues"

@dlt.resource(table_name="issues", write_disposition="merge", primary_key="id")
def issues():
    next_url = URL
    params = {"state": "open", "per_page": 100}

    while next_url:
        response = requests.get(next_url, params=params, timeout=30)
        response.raise_for_status()  # stop if the request failed

        for item in response.json():
            if "pull_request" in item:  # skip pull requests
                continue
            yield {
                "id": item["id"],
                "number": item["number"],
                "title": item["title"],
                "body": item["body"] or "",
                "labels": ", ".join(label["name"] for label in item["labels"]),
                "url": item["html_url"],
            }

        next_url = response.links.get("next", {}).get("url")
        params = None  # the next URL already includes them

if __name__ == "__main__":
    pipeline = dlt.pipeline(
        pipeline_name="github_issues",
        destination="duckdb",
        dataset_name="github",
    )
    print(pipeline.run(issues()))

    with pipeline.sql_client() as client:
        print(client.execute_sql("SELECT COUNT(*) FROM issues"))