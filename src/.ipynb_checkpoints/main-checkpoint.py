# “What is the order of actions? What runs first?” the controller

from utils import safe_read_lines
from parser import parse_log_line
from reporter import generate_reports

def main():
    lines = safe_read_lines('data/auth.log')
    parsed_log = []
    for line in lines:
        parsed = parse_log_line(line)
        parsed_log.append(parsed)
        
    generate_reports(parsed_log)

if __name__ == "__main__":
    main()
    