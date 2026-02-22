with open('Test.txt', 'r') as rf:
    with open('Test-copy.txt', 'w') as wf:
        for line in rf:
            wf.write(line)