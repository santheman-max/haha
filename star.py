
import subprocess
import os
import random
from datetime import datetime, timedelta

random.seed(42)

WEEKS = 52
today = datetime.now().date()
start_date = today - timedelta(days=WEEKS * 7)

# Heart equation, mapped onto the contribution grid
def is_heart(x, y):
    return (x*x + y*y - 1)**3 - x*x*y**3 <= 0

# Generate commits
for week in range(WEEKS):
    for day in range(7):

        # Normalize coordinates
        x = (week - 25.5) / 19
        y = (3 - day) / 3.0

        if not is_heart(x, y):
            continue

        # Vary intensity towards the center
        intensity = random.choices(
            [1, 2, 3, 4],
            weights=[15, 25, 30, 30]
        )[0]

        commit_date = start_date + timedelta(
            days=week * 7 + day
        )

        if commit_date >= today:
            continue

        timestamp = datetime.combine(
            commit_date,
            datetime.min.time().replace(hour=12)
        ).astimezone().isoformat()

        env = os.environ.copy()
        env["GIT_AUTHOR_DATE"] = timestamp
        env["GIT_COMMITTER_DATE"] = timestamp

        for _ in range(intensity):
            subprocess.run(
                [
                    "git", "commit",
                    "--allow-empty",
                    "-m", "chore: contribution"
                ],
                check=True,
                env=env
            )

print("Heart pattern generated!")
