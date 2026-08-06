# CodeAlpha_EmailExtractor
A command-line Email Address Extractor developed in Python. The application reads text files, extracts valid email addresses using regular expressions, removes duplicate entries, sorts, and saves the extracted addresses. It demonstrates file handling, regular expressions, modular programming, exception handling, and data processing.

# Email Address Extractor

A command-line Email Address Extractor developed in Python as part of the **CodeAlpha Python Programming Internship**.

## Overview

The Email Address Extractor is a console-based Python application that reads a text file, identifies valid email addresses using Regular Expressions (Regex), removes duplicate entries, sorts the extracted email addresses alphabetically, and saves the final results to a new text file.

This project demonstrates practical Python programming concepts such as file handling, regular expressions, exception handling, and modular programming while maintaining a clean and maintainable code structure.

---

## Features

- Read email addresses from a text file
- Extract valid email addresses using Regular Expressions (Regex)
- Remove duplicate email addresses
- Sort extracted email addresses alphabetically
- Save extracted email addresses to a new text file
- Display extraction summary
- Handle invalid or missing input files
- Modular and well-structured code

---

## Technologies Used

- Python 3
- Standard Library
  - `re` (Regular Expressions)

---

## Project Structure

```text
CodeAlpha_EmailExtractor/
│
├── email_extractor.py
├── contacts.txt
├── extracted_emails.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/CodeAlpha_EmailExtractor.git
```

### 2. Navigate to the project directory

```bash
cd CodeAlpha_EmailExtractor
```

### 3. Run the program

```bash
python email_extractor.py
```

### 4. Enter the input file name

Example:

```text
contacts.txt
```

---

## Sample Input

```text
Welcome to our company.

support@example.com
sales@example.org
john.doe@gmail.com
support@example.com
hr@company.co.in

Invalid@email
hello@domain
```

---

## Sample Output

```text
=================================================================
                 EMAIL ADDRESS EXTRACTOR
=================================================================

Enter input text file : contacts.txt

=================================================================
                    EXTRACTION SUMMARY
=================================================================

Total Emails Found      : 5
Unique Emails           : 4
Duplicates Removed      : 1

Output File             : extracted_emails.txt

Email addresses extracted successfully.
```

---

## Output File

```text
hr@company.co.in
john.doe@gmail.com
sales@example.org
support@example.com
```

---

## Concepts Demonstrated

- Variables and Constants
- Functions
- Lists and Sets
- Loops
- String Manipulation
- File Handling
- Exception Handling
- Regular Expressions (Regex)
- Input Validation
- Modular Programming

---

## Future Improvements

- Support multiple file formats (.csv, .log)
- Allow custom output file names
- Export extracted email addresses to CSV
- Display extraction progress for large files
- Build a graphical user interface (GUI)
- Validate email domains using DNS lookup
- Support recursive folder scanning

---

## Author

**Ayush Jena**

CodeAlpha Python Programming Internship

---

## License

This project is licensed under the MIT License.
