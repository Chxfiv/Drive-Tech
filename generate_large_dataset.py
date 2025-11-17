import csv
import random
from datetime import datetime, timedelta
import sys
sys.stdout.reconfigure(encoding='utf-8')

# Indian cities and locations
cities = ['Delhi', 'Mumbai', 'Bangalore', 'Chennai', 'Hyderabad', 'Pune', 'Kolkata', 'Ahmedabad', 'Jaipur', 'Lucknow', 'Kanpur', 'Nagpur', 'Indore', 'Thane', 'Bhopal', 'Visakhapatnam', 'Pimpri', 'Patna', 'Vadodara', 'Ghaziabad', 'Ludhiana', 'Agra', 'Nashik', 'Faridabad', 'Meerut', 'Rajkot', 'Kalyan', 'Vasai', 'Varanasi', 'Srinagar', 'Aurangabad', 'Dhanbad', 'Amritsar', 'Navi_Mumbai', 'Allahabad', 'Ranchi', 'Howrah', 'Coimbatore', 'Jabalpur', 'Gwalior', 'Vijayawada', 'Jodhpur', 'Madurai', 'Raipur', 'Kota', 'Chandigarh', 'Guwahati', 'Solapur', 'Hubli', 'Tiruchirappalli', 'Bareilly', 'Mysore', 'Tiruppur', 'Gurgaon', 'Aligarh', 'Jalandhar', 'Bhubaneswar', 'Salem', 'Warangal', 'Guntur', 'Bhiwandi', 'Saharanpur', 'Gorakhpur', 'Bikaner', 'Amravati', 'Noida', 'Jamshedpur', 'Bhilai', 'Cuttack', 'Firozabad', 'Kochi', 'Nellore', 'Bhavnagar', 'Dehradun', 'Durgapur', 'Asansol', 'Rourkela', 'Nanded', 'Kolhapur', 'Ajmer', 'Akola', 'Gulbarga', 'Jamnagar', 'Ujjain', 'Loni', 'Siliguri', 'Jhansi', 'Ulhasnagar', 'Jammu', 'Sangli', 'Mangalore', 'Erode', 'Belgaum', 'Ambattur', 'Tirunelveli', 'Malegaon', 'Gaya', 'Jalgaon', 'Udaipur', 'Maheshtala']

locations = ['Ring_Road', 'Highway', 'Express_Way', 'Main_Road', 'Bypass', 'Flyover', 'Bridge', 'Tunnel', 'Junction', 'Circle', 'Market_Area', 'IT_Park', 'Airport_Road', 'Railway_Station', 'Bus_Stand', 'Mall_Road', 'Industrial_Area', 'Residential_Area', 'Commercial_Complex', 'Metro_Station']

weather_conditions = ['clear', 'rain', 'fog', 'cloudy', 'storm', 'drizzle', 'heavy_rain', 'mist', 'haze', 'sunny']
road_qualities = ['excellent', 'good', 'fair', 'poor', 'very_poor']
congestion_levels = ['low', 'medium', 'high', 'very_high']
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

# Accident data
severities = ['minor', 'moderate', 'severe', 'fatal']
location_types = ['city', 'highway', 'rural', 'suburban']
vehicle_types = ['car', 'bike', 'truck', 'bus', 'auto', 'scooter', 'tractor', 'jeep', 'van', 'tempo']
times_of_day = ['early_morning', 'morning', 'afternoon', 'evening', 'night', 'late_night', 'dawn', 'dusk', 'rush_hour', 'lunch']
causes = ['speeding', 'brake_failure', 'tire_blowout', 'drunk_driving', 'distracted_driving', 'poor_visibility', 'wet_road', 'pothole', 'signal_jump', 'wrong_way', 'fatigue_driving', 'mechanical_failure', 'construction_zone', 'animal_crossing', 'landslide', 'waterlogging', 'bridge_collapse', 'head_on_collision', 'rear_end', 'lane_change', 'u_turn', 'parking_accident', 'door_opening', 'speed_breaker', 'roundabout', 'intersection', 'traffic_jam', 'poor_lighting', 'jackknife', 'multi_vehicle', 'pile_up', 'rollover', 'skidding', 'hydroplaning', 'load_shift', 'passenger_fall', 'guardrail_breach', 'cliff_fall', 'flash_flood', 'bridge_washout']

def generate_traffic_data(num_records=1000):
    with open('sample_traffic_data.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['hour', 'vehicle_count', 'congestion_level', 'day_of_week', 'location', 'weather_condition', 'road_quality'])
        
        for i in range(num_records):
            hour = random.randint(0, 23)
            
            # Rush hour patterns
            if hour in [7, 8, 9, 17, 18, 19]:
                vehicle_count = random.randint(200, 500)
                congestion = random.choice(['high', 'very_high'])
            elif hour in [10, 11, 12, 13, 14, 15, 16]:
                vehicle_count = random.randint(150, 350)
                congestion = random.choice(['medium', 'high'])
            else:
                vehicle_count = random.randint(50, 200)
                congestion = random.choice(['low', 'medium'])
            
            city = random.choice(cities)
            location_type = random.choice(locations)
            location = f"{city}_{location_type}"
            
            writer.writerow([
                hour,
                vehicle_count,
                congestion,
                random.choice(days),
                location,
                random.choice(weather_conditions),
                random.choice(road_qualities)
            ])

def generate_accident_data(num_records=1000):
    with open('sample_accident_data.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['severity', 'casualties', 'location_type', 'weather_condition', 'time_of_day', 'vehicle_type', 'cause', 'location_name'])
        
        for i in range(num_records):
            severity = random.choice(severities)
            
            # Casualties based on severity
            if severity == 'minor':
                casualties = random.randint(0, 2)
            elif severity == 'moderate':
                casualties = random.randint(1, 5)
            elif severity == 'severe':
                casualties = random.randint(3, 10)
            else:  # fatal
                casualties = random.randint(5, 25)
            
            city = random.choice(cities)
            location_type_val = random.choice(location_types)
            
            if location_type_val == 'highway':
                location_name = f"NH{random.randint(1, 50)}_{city}"
            elif location_type_val == 'city':
                location_name = f"{city}_{random.choice(locations)}"
            else:
                location_name = f"{city}_{location_type_val}_Road"
            
            writer.writerow([
                severity,
                casualties,
                location_type_val,
                random.choice(weather_conditions),
                random.choice(times_of_day),
                random.choice(vehicle_types),
                random.choice(causes),
                location_name
            ])

if __name__ == "__main__":
    print("Generating 1000+ traffic records...")
    generate_traffic_data(1200)
    print("Traffic data generated!")
    
    print("Generating 1000+ accident records...")
    generate_accident_data(1100)
    print("Accident data generated!")
    
    print("Total 2300+ records created!")