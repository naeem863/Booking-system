import pandas as pd
import os
import random
import matplotlib.pyplot as plt
from datetime import datetime


data = {
    "Country": [
        "India", "India", "USA", "USA", "Canada", "Canada", "Australia", "Australia", "UK", "UK"
    ],
    "State": [
        "Maharashtra", "Gujarat", "California", "Texas",
        "Ontario", "Quebec", "New South Wales", "Victoria",
        "England", "Scotland"
    ],
    "City1": [
        "Mumbai", "Ahmedabad", "Los Angeles", "Houston",
        "Toronto", "Montreal", "Sydney", "Melbourne",
        "London", "Edinburgh"
    ],
    "City2": [
        "Pune", "Surat", "San Francisco", "Dallas",
        "Ottawa", "Quebec City", "Newcastle", "Geelong",
        "Manchester", "Glasgow"
    ]
}

df = pd.DataFrame(data)

# --- City Area Points ---
area_points = {
    "Mumbai": ["Andheri", "Bandra", "Dadar", "Colaba", "Thane"],
    "Pune": ["Kothrud", "Viman Nagar", "Shivajinagar", "Hinjewadi", "Wakad"],
    "Ahmedabad": ["Navrangpura", "Maninagar", "Bopal", "Vastrapur", "Paldi"],
    "Surat": ["Adajan", "Vesu", "Katargam", "Varachha", "Udhna"],
    "Los Angeles": ["Downtown", "Hollywood", "Beverly Hills", "Santa Monica", "Pasadena"],
    "San Francisco": ["Downtown", "Mission District", "SoMa", "Chinatown", "Fisherman's Wharf"],
    "Houston": ["Downtown", "Midtown", "Uptown", "Montrose", "Heights"],
    "Dallas": ["Irving", "Plano", "Garland", "Frisco", "Arlington"],
    "Toronto": ["Downtown", "Scarborough", "North York", "Etobicoke", "Markham"],
    "Ottawa": ["Kanata", "Nepean", "Orleans", "Downtown", "Barrhaven"],
    "Montreal": ["Old Montreal", "Plateau", "Downtown", "Laval", "Westmount"],
    "Quebec City": ["Old Quebec", "Sainte-Foy", "Beauport", "Charlesbourg", "Limoilou"],
    "Sydney": ["Parramatta", "Bondi", "Chatswood", "Manly", "Newtown"],
    "Melbourne": ["CBD", "Richmond", "Docklands", "Fitzroy", "St Kilda"],
    "Newcastle": ["Hamilton", "Merewether", "Mayfield", "Jesmond", "Charlestown"],
    "Geelong": ["Belmont", "Highton", "Grovedale", "Newtown", "Lara"],
    "London": ["Chelsea", "Camden", "Kensington", "Westminster", "Greenwich"],
    "Manchester": ["Didsbury", "Rusholme", "Salford", "Ancoats", "Chorlton"],
    "Edinburgh": ["Leith", "Old Town", "New Town", "Morningside", "Stockbridge"],
    "Glasgow": ["Partick", "Hillhead", "Merchant City", "Shawlands", "Govan"]
}

# --- User Booking Flow ---
print(" Welcome to the Booking System ")
name = input("Enter your name: ")
contact = input("Enter your contact number: ")
email = input("Enter your email address: ")

countries = df["Country"].unique()
print("\nAvailable Countries:")
for i, country in enumerate(countries, 1):
    print(f"{i}. {country}")

country_choice = int(input("Select your country (1-5): "))
selected_country = countries[country_choice - 1]

filtered_states = df[df["Country"] == selected_country]
print(f"\nAvailable States in {selected_country}:")
for i, state in enumerate(filtered_states["State"], 1):
    print(f"{i}. {state}")

state_choice = int(input("Select your state (1-2): "))
selected_state = filtered_states["State"].iloc[state_choice - 1]

row = filtered_states[filtered_states["State"] == selected_state].iloc[0]
cities = [row["City1"], row["City2"]]
print(f"\nAvailable Cities in {selected_state}:")
for i, city in enumerate(cities, 1):
    print(f"{i}. {city}")

city_choice = int(input("Select your city (1-2): "))
selected_city = cities[city_choice - 1]

cars = {
    "Sedan": 20,
    "SUV": 30,
    "Hatchback": 15,
    "Luxury": 50
}

print("\nAvailable Cars:")
for i, car in enumerate(cars.keys(), 1):
    print(f"{i}. {car}")

car_choice = int(input("Select your car (1-4): "))
selected_car = list(cars.keys())[car_choice - 1]
rate_per_km = cars[selected_car]

date_str = input("\nEnter the booking date (YYYY-MM-DD): ")
booking_date = datetime.strptime(date_str, "%Y-%m-%d")

areas = area_points[selected_city]
print(f"\nAvailable Pickup/Drop Points in {selected_city}:")
for i, area in enumerate(areas, 1):
    print(f"{i}. {area}")

pickup_choice = int(input("Select your Pickup Point (1-5): "))
drop_choice = int(input("Select your Drop Point (1-5): "))

pickup_point = areas[pickup_choice - 1]
drop_point = areas[drop_choice - 1]

distance_km = random.randint(5, 50)
charges = distance_km * rate_per_km

booking_data = {
    "Name": name,
    "Contact": contact,
    "Email": email,
    "Country": selected_country,
    "State": selected_state,
    "City": selected_city,
    "Car": selected_car,
    "Rate_per_km": rate_per_km,
    "Pickup_Point": pickup_point,
    "Drop_Point": drop_point,
    "Distance_km": distance_km,
    "Charges": charges,
    "Booking_Date": booking_date.strftime("%Y-%m-%d")
}

booking_df = pd.DataFrame([booking_data])

file_path = 'bookings.csv'

if os.path.exists(file_path):
    existing_df = pd.read_csv(file_path)
    updated_df = pd.concat([existing_df, booking_df], ignore_index=True)
else:
    updated_df = booking_df

updated_df.index = range(1, len(updated_df) + 1)
updated_df.to_csv(file_path, index_label="Index")

print("\nBooking saved successfully!")
print("Details have been stored in 'bookings.csv'.")
print("\nYour Booking Summary:")
print(booking_df.to_string(index=False))

OWNER_PASSWORD = "admin123"  # change this to your secure password

print("\n--- Owner Access ---")
owner_login = input("Are you the owner? (yes/no): ").strip().lower()

if owner_login == "yes":
    password = input("Enter Owner Password: ").strip()
    if password == OWNER_PASSWORD:
        
        updated_df['Booking_Date'] = pd.to_datetime(updated_df['Booking_Date'])
        updated_df['Month'] = updated_df['Booking_Date'].dt.strftime("%B")

        month_order = [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ]

        monthly_revenue = (
            updated_df.groupby('Month')['Charges']
            .sum()
            .reindex(month_order)
            .dropna()
        )

        print("\nUpdated Monthly Revenue (₹):")
        print(monthly_revenue)

        show_graph = input("\nDo you want to see the Monthly Revenue Graph? (yes/no): ").strip().lower()
        if show_graph == "yes":
            plt.figure(figsize=(10, 6))
            ax = monthly_revenue.plot(kind='bar', color='skyblue', edgecolor='black')

            for i, v in enumerate(monthly_revenue):
                ax.text(i, v + max(monthly_revenue)*0.01, f"₹{int(v)}", ha='center', va='bottom', fontweight='bold')

            plt.title("Monthly Revenue Overview")
            plt.xlabel("Month")
            plt.ylabel("Revenue (₹)")
            plt.xticks(rotation=45)
            plt.grid(axis='y', linestyle='--', alpha=0.7)
            plt.tight_layout()
            plt.show()
        else:
            print("\nRevenue graph access skipped.")
    else:
        print("\nIncorrect password! Revenue access denied.")
else:
    print("\nThank you for using the Booking System.")
