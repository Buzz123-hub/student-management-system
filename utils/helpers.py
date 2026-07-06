"""
Helper Functions Module
Utility functions for common operations
"""

import os
from datetime import datetime


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header(title):
    print("\n" + "="*60)
    print(f"  {title.center(60)}")
    print("="*60)


def print_subheader(title):
    print(f"\n{title}")
    print("-" * len(title))


def print_success(message):
    print(f"✓ {message}")


def print_error(message):
    print(f"✗ {message}")


def print_info(message):
    print(f"ℹ {message}")


def print_warning(message):
    print(f"⚠ {message}")


def confirm_action(message="Are you sure?"):
    response = input(f"\n{message} (yes/no): ").strip().lower()
    return response in ['yes', 'y']


def pause():
    input("\nPress Enter to continue...")


def print_table(headers, rows):
    if not rows:
        print("No data to display.")
        return

    col_widths = [len(str(header)) for header in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))

    header_row = " | ".join(str(header).ljust(col_widths[i]) for i, header in enumerate(headers))
    print("\n" + header_row)
    print("-" * len(header_row))

    for row in rows:
        formatted_row = " | ".join(str(cell).ljust(col_widths[i]) for i, cell in enumerate(row))
        print(formatted_row)
    print()


def get_menu_choice(options_count):
    while True:
        try:
            choice = input("\nEnter your choice: ").strip()
            choice_num = int(choice)
            if 1 <= choice_num <= options_count:
                return choice_num
            print(f"✗ Please enter a number between 1 and {options_count}")
        except ValueError:
            print("✗ Invalid input! Please enter a number")


def truncate_string(text, length=50):
    if len(text) > length:
        return text[:length-3] + "..."
    return text
