import csv
with open('data1.csv','rt') as f:
    data = csv.reader(f)
    #reader function to geneate  reader  object
    for row in data:
        print(row)
