"""
    File handling in Python
    Read the contents of input.txt.
    Count the number of words in the file.
    Convert all text to uppercase.
    Write the processed text and the word count to a new file called output.txt.
    Print a success message once the new file is created.
    """
try:  
    # Open the input file in read mode
    with open('inputtext.txt','r') as file:
        data = file.read()
        # print(data)
        # Count the number of words in the file
        word_count = len(data.split())
        # Convert all text to uppercase
        data_upper = data.upper()
        # Prepare the content to write to the output file
        output_content = f"word count: {word_count}\n\n content:\n\n{data_upper}"
        # process and write
        with open('output.txt','w') as file:
            output = file.write(output_content)
except Exception as e:
    print(f"An error occurred: {e}")
    
# Print a success message
print("File 'output.txt' created successfully with processed content.")
