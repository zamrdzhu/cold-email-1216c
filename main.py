"""Write the cold-email formula entry to /output/entry.txt."""
import os

ENTRY = """SUBJECT — pick one:
1. {{FirstName}}, idea for {{Company}}'s {{pain}}
2. How {{peer company}} cut {{pain}} by {{%}}
3. {{trigger}} at {{Company}}?
4. Worth fixing {{pain}} this quarter?

OPENER:
Hi {{FirstName}} — saw {{trigger: hire/launch/post}} at {{Company}}. Teams at your stage usually hit {{pain}} when {{situation}}.

EMAIL:
We help {{role/team}} {{outcome}} without {{usual hassle}}. {{Product}} {{one-line mechanism}}, so you can {{benefit}} within {{timeframe}}.
{{Peer company}} used it to {{result with a number}}.
Open to a 12-minute look for {{Company}}? Reply "yes" and I'll send two times — or point me to whoever owns {{area}}.
— {{Your name}}, {{Title}}

FOLLOW-UP (3 days later):
{{FirstName}}, floating this up: if {{pain}} costs you {{metric}}, I'll send a 2-minute teardown of {{Company}}'s {{process}} — no call needed. Reply "send" and it's yours; "no" and I won't follow up again.

RULE: one trigger, one pain, one number, one ask. If a line fits every prospect, cut it.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
