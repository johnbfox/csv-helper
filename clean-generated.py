import csv

with open('input.csv', mode='r', newline='') as infile, open('output.csv', mode='w', newline='') as outfile:
    reader = csv.DictReader(infile)
    fieldnames = [name for name in reader.fieldnames if name != 'good_column']
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    
    writer.writeheader()
    for row in reader:
        del row['good_column']
        writer.writerow(row)