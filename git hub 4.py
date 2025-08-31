def modify_file_content(text):
    """
    Modify the content of the file.
    In this example, we make the text uppercase.
    You can change this function to any transformation you want.
    """
    return text.upper()


def main():
    # Ask user for filename
    filename = input("Enter the filename to read: ")

    try:
        # Try opening and reading the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content
        modified_content = modify_file_content(content)

        # Write the modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"✅ File processed successfully! Modified file saved as '{new_filename}'")

    except FileNotFoundError:
        print("❌ Error: The file does not exist. Please check the filename and try again.")
    except PermissionError:
        print("❌ Error: Permission denied. You don’t have rights to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
