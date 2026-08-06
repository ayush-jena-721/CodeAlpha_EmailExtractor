# ==========================================
# CodeAlpha Internship Project
# Project : Email Address Extractor
# Author  : Ayush Jena
# ==========================================
import re
# ==========================================
# Application Configuration
# ==========================================
LINE_WIDTH = 65
OUTPUT_FILE = "extracted_emails.txt"

# ==========================================
# Functions
# ==========================================

def display_title():
    """
    Display the application title.
    """
    print("=" * LINE_WIDTH)
    print("EMAIL ADDRESS EXTRACTOR".center(LINE_WIDTH))
    print("=" * LINE_WIDTH)
    print("Extract valid email addresses from a text file.")
    print("Developed for CodeAlpha Internship")
    print("=" * LINE_WIDTH)

def get_input_file():
    """
    Ask the user for the input file name.
    """
    while True:
        file_name = input(
            "\nEnter input text file : "
        ).strip()
        if file_name:
            return file_name
        print("File name cannot be empty.")
        
def read_input_file(file_name):
    """
    Read and return the contents of the input file.
    """
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"\n '{file_name}' was not found.")
        print("Make sure the file exists in the project folder.")
        return None

def extract_email_addresses(file_contents):
    """
    Extract all valid email addresses from the file contents.
    """
    email_pattern = (
        r"[a-zA-Z0-9._%+-]+"
        r"@[a-zA-Z0-9.-]+"
        r"\.[a-zA-Z]+"
    )
    email_addresses = [
    email.lower()
    for email in re.findall(
        email_pattern,
        file_contents
    )
    ]
    return email_addresses

def remove_duplicate_emails(email_addresses):
    """
    Remove duplicate email addresses.
    """
    unique_emails = sorted(
        set(email_addresses)
    )
    return unique_emails

def display_summary(
    total_emails,
    unique_emails
):
    """
    Display extraction statistics.
    """
    duplicates_removed = (
        total_emails - unique_emails
    )
    print("\n" + "=" * LINE_WIDTH)
    print("EXTRACTION SUMMARY".center(LINE_WIDTH))
    print("=" * LINE_WIDTH)
    print(f"Total Emails Found      : {total_emails}")
    print(f"Unique Emails           : {unique_emails}")
    print(f"Duplicates Removed      : {duplicates_removed}")
    print("=" * LINE_WIDTH)
    
def save_email_addresses(email_addresses):
    """
    Save the extracted email addresses to the output file.
    """
    try:
        with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
            for email in email_addresses:
                file.write(email + "\n")
        return True
    except OSError:
        return False
def main():
    """
    Run the Email Address Extractor application.
    """
    display_title()
    while True:
        file_name = get_input_file()
        file_contents = read_input_file(file_name)
        if file_contents is not None:
            break
        print("\nPlease try again.")
    email_addresses = extract_email_addresses(
        file_contents
    )
    unique_emails = remove_duplicate_emails(
        email_addresses
    )
    display_summary(
        len(email_addresses),
        len(unique_emails)
    )
    if save_email_addresses(unique_emails):
        print(f"\nOutput File : {OUTPUT_FILE}")
        print("\nEmail addresses extracted successfully.")
    else:
        print("\nFailed to save the output file.")
        
if __name__ == "__main__":
    main()