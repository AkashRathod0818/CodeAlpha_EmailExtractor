# Email Extractor
# Reads a text file, finds all email addresses using regex,
# removes duplicates, and saves them to another file.

import re

INPUT_FILE = "input.txt"
OUTPUT_FILE = "emails.txt"

# Pattern for a typical email address
EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"


def read_text(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()


def extract_emails(text):
    found = re.findall(EMAIL_PATTERN, text)
    # Remove duplicates but keep the original order
    unique = []
    for email in found:
        if email not in unique:
            unique.append(email)
    return unique


def save_emails(emails, filename):
    with open(filename, "w", encoding="utf-8") as f:
        for email in emails:
            f.write(email + "\n")


def main():
    try:
        text = read_text(INPUT_FILE)
    except FileNotFoundError:
        print(f"Could not find {INPUT_FILE}. Create it in the same folder.")
        return

    emails = extract_emails(text)

    if not emails:
        print("No email addresses found.")
        return

    save_emails(emails, OUTPUT_FILE)

    print(f"Found {len(emails)} unique email address(es):")
    for email in emails:
        print("  " + email)
    print(f"\nSaved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()