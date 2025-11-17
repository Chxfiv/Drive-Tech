import csv
import random
from datetime import datetime, timedelta

# Data patterns from existing file
severities = ['minor', 'moderate', 'severe', 'fatal']
location_types = ['city', 'suburban', 'rural', 'highway']
weather_conditions = ['sunny', 'cloudy', 'rain', 'heavy_rain', 'drizzle', 'fog', 'mist', 'storm', 'haze', 'clear']
times_of_day = ['dawn', 'early_morning', 'morning', 'lunch', 'afternoon', 'dusk', 'evening', 'night', 'late_night', 'rush_hour']
vehicle_types = ['car', 'bike', 'scooter', 'bus', 'truck', 'van', 'auto', 'tempo', 'jeep', 'tractor']
causes = [
    'speeding', 'drunk_driving', 'distracted_driving', 'fatigue_driving', 'brake_failure',
    'tire_blowout', 'mechanical_failure', 'rear_end', 'head_on_collision', 'multi_vehicle',
    'rollover', 'jackknife', 'skidding', 'hydroplaning', 'wet_road', 'poor_visibility',
    'poor_lighting', 'signal_jump', 'wrong_way', 'lane_change', 'u_turn', 'intersection',
    'roundabout', 'parking_accident', 'door_opening', 'passenger_fall', 'load_shift',
    'speed_breaker', 'pothole', 'guardrail_breach', 'bridge_collapse', 'bridge_washout',
    'cliff_fall', 'landslide', 'flash_flood', 'waterlogging', 'construction_zone',
    'traffic_jam', 'pile_up', 'animal_crossing'
]

# Indian cities and locations
cities = [
    'Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai', 'Kolkata', 'Pune', 'Ahmedabad',
    'Jaipur', 'Lucknow', 'Kanpur', 'Nagpur', 'Indore', 'Thane', 'Bhopal', 'Visakhapatnam',
    'Patna', 'Vadodara', 'Ghaziabad', 'Ludhiana', 'Agra', 'Nashik', 'Faridabad', 'Meerut',
    'Rajkot', 'Kalyan', 'Vasai', 'Varanasi', 'Srinagar', 'Aurangabad', 'Dhanbad', 'Amritsar',
    'Allahabad', 'Ranchi', 'Howrah', 'Coimbatore', 'Jabalpur', 'Gwalior', 'Vijayawada',
    'Jodhpur', 'Madurai', 'Raipur', 'Kota', 'Guwahati', 'Chandigarh', 'Solapur', 'Hubli',
    'Tiruchirappalli', 'Bareilly', 'Mysore', 'Tiruppur', 'Gurgaon', 'Aligarh', 'Jalandhar',
    'Bhubaneswar', 'Salem', 'Mira', 'Warangal', 'Guntur', 'Bhiwandi', 'Saharanpur', 'Gorakhpur',
    'Bikaner', 'Amravati', 'Noida', 'Jamshedpur', 'Bhilai', 'Cuttack', 'Firozabad', 'Kochi',
    'Nellore', 'Bhavnagar', 'Dehradun', 'Durgapur', 'Asansol', 'Rourkela', 'Nanded', 'Kolhapur',
    'Ajmer', 'Akola', 'Gulbarga', 'Jamnagar', 'Ujjain', 'Loni', 'Siliguri', 'Jhansi',
    'Ulhasnagar', 'Jammu', 'Sangli', 'Malegaon', 'Gaya', 'Jalgaon', 'Udaipur', 'Maheshtala',
    'Tirunelveli', 'Mangalore', 'Erode', 'Belgaum', 'Ambattur', 'Pimpri', 'Nashik'
]

location_suffixes = [
    'Highway', 'Main_Road', 'Ring_Road', 'Bypass', 'Express_Way', 'Circle', 'Junction',
    'Bridge', 'Flyover', 'Tunnel', 'Railway_Station', 'Bus_Stand', 'Airport_Road',
    'IT_Park', 'Industrial_Area', 'Commercial_Complex', 'Market_Area', 'Residential_Area',
    'Metro_Station', 'Mall_Road', 'rural_Road', 'suburban_Road'
]

highways = [f'NH{i}' for i in range(1, 51)]

def generate_casualties(severity):
    """Generate realistic casualty numbers based on severity"""
    if severity == 'minor':
        return random.choices([0, 1, 2], weights=[40, 40, 20])[0]
    elif severity == 'moderate':
        return random.randint(1, 5)
    elif severity == 'severe':
        return random.randint(3, 10)
    else:  # fatal
        return random.randint(5, 25)

def generate_location_name(location_type):
    """Generate realistic location names"""
    if location_type == 'highway':
        highway = random.choice(highways)
        city = random.choice(cities)
        return f"{highway}_{city}"
    else:
        city = random.choice(cities)
        suffix = random.choice(location_suffixes)
        return f"{city}_{suffix}"

def generate_accident_record():
    """Generate a single accident record"""
    severity = random.choice(severities)
    casualties = generate_casualties(severity)
    location_type = random.choice(location_types)
    weather_condition = random.choice(weather_conditions)
    time_of_day = random.choice(times_of_day)
    vehicle_type = random.choice(vehicle_types)
    cause = random.choice(causes)
    location_name = generate_location_name(location_type)
    
    return {
        'severity': severity,
        'casualties': casualties,
        'location_type': location_type,
        'weather_condition': weather_condition,
        'time_of_day': time_of_day,
        'vehicle_type': vehicle_type,
        'cause': cause,
        'location_name': location_name
    }

def main():
    # Read existing data to count current records
    existing_records = []
    try:
        with open('sample_accident_data.csv', 'r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            existing_records = list(reader)
    except FileNotFoundError:
        print("Existing file not found, creating new file")
    
    current_count = len(existing_records)
    target_count = 2000
    records_to_generate = target_count - current_count
    
    print(f"Current records: {current_count}")
    print(f"Target records: {target_count}")
    print(f"Generating {records_to_generate} additional records...")
    
    # Generate additional records
    new_records = []
    for i in range(records_to_generate):
        new_records.append(generate_accident_record())
        if (i + 1) % 100 == 0:
            print(f"Generated {i + 1} records...")
    
    # Combine existing and new records
    all_records = existing_records + new_records
    
    # Write to new file
    output_file = 'accident_report(2).csv'
    with open(output_file, 'w', newline='', encoding='utf-8') as file:
        fieldnames = ['severity', 'casualties', 'location_type', 'weather_condition', 
                     'time_of_day', 'vehicle_type', 'cause', 'location_name']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_records)
    
    print(f"Successfully created {output_file} with {len(all_records)} records")

if __name__ == "__main__":
    main()