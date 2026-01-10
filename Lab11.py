"""CS 108 - Lab/Homework X.X

Making Lab 11_3 with proper format

@author: Jake Wierda (2122267)
@date: semester, year
"""
import csv

def read_from_csv(filename):
    """Read data from a csv file and print them on screen.

    The first line of the file consists of a number of headings.
    The second line and after consist of data under the headings.

    Parameters
    ----------
    filename : str
        the name of the file to be read
       
    Returns
    -------
    None
   
    Side effects
    ------------
    Print the headings/data in the csv file with
    - " || " between adjacent headings and
    - " | " between adjacent data.
   
    """
    with open(filename) as csv_file:
        csv_reader = csv.reader(csv_file, delimiter=',')
    rows = list(csv_reader)
       
    col_widths = [max(len(item) for item in col) for col in (rows)]
    header_separator = "||"
    data_separaotr = "|"
    header = rows[0]
    form_of_header = header_separator.join(f"{header[i]:<{col_widths[i]}}" for i in range(len(header)))
    for i in rows:
        form_of_data = data_separator.join(f"{row[i]:<{col_widths[i]}}" for i in range(len(row)))
        print(f"{row} {data_separator}{form_of_row}")

       
   
    print(f'{form_header}')
   
   
    return

read_from_csv("sample.csv")