from datetime import datetime

from airflow.sdk import dag, task


@dag(schedule="@daily", start_date=datetime(2026, 12, 1), catchup=False)
def issue_scout():

    @task.bash(retries=2)
    def load_issues():
        return "cd ~/issue-scout && .venv/bin/python load_issues.py"

    load_issues()


issue_scout()