
import subprocess
import os
import random
import math
from datetime import datetime, timedelta

random.seed(42)

WEEKS = 52
today = datetime.now().date()
start_date = today - timedelta(days=WEEKS * 7)

def inside_star(x, y):
    # Five-pointed star polygon
    points = []

    for i in range(10):
        angle = math.pi / 2 + i * math.pi / 5
        radius = 1.0 if i % 2 == 0 else 0.42
        points.append((
            radius * math.cos(angle),
            radius * math.sin(angle)
        ))

    inside = False
    j = len(points) - 1

    for i in range(len(points)):
        xi, yi = points[i]
        xj, yj = points[j]

        if ((yi > y) != (yj > y)) and (
            x < (xj - xi) * (y - yi) / (yj - yi) + xi
        ):
            inside = not inside

        j = i

    return inside


for week in range(WEEKS):
    for day in range(7):

        x = (week - 25.5) / 20
        y = (3 - day) / 3.0

        if not inside_star(x, y):
            continue

        commits = random.randint(1, 4)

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

        for _ in range(commits):
            subprocess.run(
                [
                    "git", "commit",
                    "--allow-empty",
                    "-m", "chore: update"
                ],
                check=True,
                env=env
            )

print("Star pattern generated!")
