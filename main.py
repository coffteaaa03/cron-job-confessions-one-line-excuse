import os

ENTRY = "My monthly payroll cron fired every minute; intern Leo got 1,440 paychecks in a day, bought the office, and now I report to his goldfish."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
