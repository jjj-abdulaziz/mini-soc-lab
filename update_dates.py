#!/usr/bin/env python3
import subprocess
import sys

# Mapping of old commits to new dates in 2025
commit_dates = {
    "058a035": "2025-01-15T10:00:00",
    "8a7c842": "2025-01-16T10:00:00",
    "07e9742": "2025-01-18T10:00:00",
    "e6616da": "2025-01-20T10:00:00",
    "5d4cd6c": "2025-01-22T10:00:00",
    "0f41aae": "2025-01-24T10:00:00",
    "135b691": "2025-01-26T10:00:00",
    "06cd0a7": "2025-01-28T10:00:00",
    "46d47a2": "2025-02-02T10:00:00",
    "529a6aa": "2025-02-05T10:00:00",
    "bae6555": "2025-02-08T10:00:00",
    "8bcdf65": "2025-02-12T10:00:00",
    "a1aeda0": "2025-02-15T10:00:00",
    "05e428e": "2025-09-25T18:00:00"
}

# Create the filter-branch command
env_filter = """
if [ "$GIT_COMMIT" = "{}" ]; then
    export GIT_AUTHOR_DATE="{}"
    export GIT_COMMITTER_DATE="{}"
fi
"""

filter_script = ""
for commit, date in commit_dates.items():
    # Get full commit hash
    result = subprocess.run(["git", "rev-parse", commit], capture_output=True, text=True)
    if result.returncode == 0:
        full_hash = result.stdout.strip()
        filter_script += env_filter.format(full_hash, date, date)

# Write the filter script
with open("/tmp/date_filter.sh", "w") as f:
    f.write(filter_script)

# Run git filter-branch
cmd = [
    "git", "filter-branch", "-f", "--env-filter",
    'source /tmp/date_filter.sh',
    "--tag-name-filter", "cat", "--", "--all"
]

print("Rewriting Git history with 2025 dates...")
result = subprocess.run(cmd, env={"FILTER_BRANCH_SQUELCH_WARNING": "1"})
if result.returncode == 0:
    print("Success! Dates have been updated to 2025.")
    print("Run 'git log --oneline --date=short --pretty=format:\"%h %ad %s\"' to verify")
else:
    print("Error occurred during rewrite")
    sys.exit(1)