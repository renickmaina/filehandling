# File Read & Write Challenge + Error Handling Lab

# Ask the user to type the name of the file to read
filename = input("Enter the name of the file to read: ")

try:
    # Try to open the file in read mode ("r")
    file = open(filename, "r")
    
    # Read the whole content of the file
    content = file.read()
    
    # Close the file after reading (good practice)
    file.close()
    
    # --- Modify the content ---
    # Example: change everything to uppercase
    modified_content = content.upper()
    
    # Ask the user for the new file name
    new_filename = input("Enter the name of the new file to save: ")
    
    # Open a new file in write mode ("w")
    new_file = open(new_filename, "w")
    
    # Write the modified content into the new file
    new_file.write(modified_content)
    
    # Close the new file
    new_file.close()
    
    print("✅ Done! The modified content has been saved.")
    
# --- Error Handling Section ---
except FileNotFoundError:
    # If the file does not exist, this message is shown
    print("❌ Error: The file you entered was not found.")
except PermissionError:
    # If you don’t have permission to read/write the file
    print("❌ Error: Permission denied.")
except Exception as e:
    # Any other unexpected error
    print("❌ An unexpected error occurred:", e)
