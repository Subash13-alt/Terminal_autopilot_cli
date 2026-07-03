DANGEROUS = [
    "rm -rf",
    "shutdown",
    "format",
    "del /f"
]

def validate(plan):

    plan_text = str(plan).lower()

    for cmd in DANGEROUS:
        if cmd in plan_text:
            return False, "HIGH"

    return True, "LOW"