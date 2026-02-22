with open('Test2.txt', 'w') as f:
    f.write('Test') # write() writes a string to the file, but since the file is opened in read mode, this will raise an error
    f.seek(0)
    f.write('R') # this will overwrite the first character of the file with 'R', but since the file is opened in read mode, this will raise an error