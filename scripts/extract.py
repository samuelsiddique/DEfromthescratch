import csv
import os

#Sample ticket fares
ticket_fares = [
    {"ticket_id": 1, "route": "ARN-LHR", "fare": 850.00, "currency": "SEK", "date": "2025-01-01"},
    {"ticket_id": 2, "route": "ARN-AMS", "fare": 650.00, "currency": "SEK", "date": "2025-01-02"},
    {"ticket_id": 3, "route": "ARN-CDG", "fare": 920.00, "currency": "SEK", "date": "2025-01-03"},
    {"ticket_id": 4, "route": "ARN-FRA", "fare": 780.00, "currency": "SEK", "date": "2025-01-04"},
    {"ticket_id": 5, "route": "ARN-JFK", "fare": 4500.00, "currency": "SEK", "date": "2025-01-05"},
]
#Saving to CSV in data folder
output_path = "data/ticket-fares.csv"

with open(output_path, mode="w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["ticket_id", "route", "fare", "currency", "date"])
    writer.writeheader()
    writer.writerows(ticket_fares)

print (f"data Extracted and saved to {output_path}")