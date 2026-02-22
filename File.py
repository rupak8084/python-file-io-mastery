with open('Test.txt', 'r') as f: # with keyword is used to open the file and automatically close it after the block is executed

    # for line in f: # iterating through the file object line by line
        # print(line, end='') # end='' prevents adding an extra newline character
    
    size_to_read = 10

    
    f_contents = f.read(size_to_read) # read() reads the entire file or a specified number of characters
    print(f_contents, end='')

    f.seek(0) # seek() moves the file pointer to a specified position (0 is the beginning of the file)

    f_contents = f.read(size_to_read) # read() reads the entire file or a specified number of characters
    print(f_contents)

    # print(f.tell()) # tell() returns the current position of the file pointer

    # while len(f_contents) > 0: # while there is still content to read
        # print(f_contents, end='*')
        # f_contents = f.read(size_to_read) 

    # f_contents = f.read(100)
    # print(f_contents, end='')



# 1) Not preferable to use open() and close() as it can lead to errors if the file is not closed properly

# f = open('Test.txt', 'r') # open() returns a file object, which is assigned to the variable f
# print(f.closed) 
# print(f.name) # prints the name of the file
# f.close() # with open() as f:  # with block automatically closes the file after the block is executed
# print(f.mode) # prints the mode in which the file was opened example: 'r' for read, 'w' for write, 'a' for append


# with open('Test.txt', 'r') as f: 
#     f_contents = f.read() # read() reads the entire file and returns it as a string
#    f_contents = f.readlines() # readlines() reads the entire file and returns it as a list of lines
#     f_contents = f.readline() # readline() reads a single line from the file and returns it as a string
#     print(f_contents)