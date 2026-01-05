# generate_reports
import csv 
import json

def generate_reports(parsed_logs):
    with open('output/report.txt', 'w') as file:
        for log in parsed_logs:
            file.write(f"Timestamp: {log.get('timestamp', 'N/A')}\n")
            file.write(f"Level: {log.get('level', 'N/A')}\n")
            file.write(f"User: {log.get('user', 'N/A')}\n")
            file.write(f"IP: {log.get('IP', 'N/A')}\n")
            file.write("--------------------\n")

    with open('output/report.csv', 'w', newline='') as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(['timestamp', 'level', 'user', 'IP'])
        for log in parsed_logs:
            writer.writerow([
                log.get('timestamp', 'N/A'),
                log.get('level', 'N/A'),
                log.get('user', 'N/A'),
                log.get('IP', 'N/A')
            ])

    with open('output/report.json', 'w') as json_file:
        json.dump(parsed_logs, json_file, indent=2, ensure_ascii=False)