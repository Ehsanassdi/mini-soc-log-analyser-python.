# How do I safely read a file

def safe_read_lines(file_path):    
    try:
        with open(file_path , 'r') as file:
            lines = file.readlines()
            return lines
    except FileNotFoundError:
        raise FileNotFoundError('file does not exist')
        