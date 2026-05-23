import csv

file_path = './data/inventory.csv'

print('Reading CSV file: {}'.format(file_path))

def read_csv(file_path):
    with open(file_path, 'r') as file:
        print('File opened successfully.'   )
        reader = csv.reader(file)
        data = [row for row in reader]
    print(data)

read_csv(file_path)