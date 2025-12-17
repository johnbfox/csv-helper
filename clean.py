import csv

input_file = "input.csv"
output_file = "output.csv"
column_to_remove = "remove_me"

with open(input_file, newline="", encoding="utf-8") as infile:
    reader = csv.DictReader(infile)
    
    # Get all fieldnames except the one we want to remove
    fieldnames = [col for col in reader.fieldnames if col != column_to_remove]
    
    with open(output_file, "w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        
        for row in reader:
            # Remove the column from each row
            row.pop(column_to_remove, None)
            writer.writerow(row)

print(f"Column '{column_to_remove}' removed and saved to {output_file}")