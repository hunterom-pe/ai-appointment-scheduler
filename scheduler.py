import json
from datetime import datetime, timedelta
from dateutil import parser

class Scheduler:
    def __init__(self, data_file='appointments.json'):
        self.data_file = data_file
        self.load_data()
    
    def load_data(self):
        """Load appointments and business rules from JSON file"""
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                self.appointments = data.get('appointments', [])
                self.business_hours = data.get('business_hours', {})
                self.appointment_duration = data.get('appointment_duration', 60)
        except FileNotFoundError:
            # If file doesn't exist, initialize with defaults
            self.appointments = []
            self.business_hours = {}
            self.appointment_duration = 60
            self.save_data()
    
    def save_data(self):
        """Save appointments back to JSON file"""
        data = {
            'appointments': self.appointments,
            'business_hours': self.business_hours,
            'appointment_duration': self.appointment_duration
        }
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def is_within_business_hours(self, date_str, time_str):
        """Check if requested time is within business hours"""
        # Parse the date to get day of week
        appointment_date = parser.parse(date_str)
        day_name = appointment_date.strftime('%A').lower()
        
        # Get business hours for that day
        hours = self.business_hours.get(day_name)
        
        if not hours or hours['start'] is None:
            return False, f"We are closed on {day_name.capitalize()}s"
        
        # Convert time string to datetime for comparison
        appointment_time = parser.parse(time_str).time()
        start_time = parser.parse(hours['start']).time()
        end_time = parser.parse(hours['end']).time()
        
        # Calculate when appointment would end
        appointment_datetime = parser.parse(f"{date_str} {time_str}")
        appointment_end = appointment_datetime + timedelta(minutes=self.appointment_duration)
        end_time_full = parser.parse(f"{date_str} {hours['end']}")
        
        # Check if appointment fits within business hours
        if appointment_time < start_time:
            return False, f"We open at {hours['start']} on {day_name.capitalize()}s"
        
        if appointment_end > end_time_full:
            return False, f"We close at {hours['end']} on {day_name.capitalize()}s. Appointment would run past closing time."
        
        return True, "Within business hours"
    
    def check_conflicts(self, date_str, time_str):
        """Check if the requested time slot conflicts with existing appointments"""
        # Parse the new appointment time
        new_start = parser.parse(f"{date_str} {time_str}")
        new_end = new_start + timedelta(minutes=self.appointment_duration)
        
        # Check against all existing appointments
        for apt in self.appointments:
            existing_start = parser.parse(f"{apt['date']} {apt['time']}")
            existing_end = existing_start + timedelta(minutes=self.appointment_duration)
            
            # Check if times overlap
            if (new_start < existing_end) and (new_end > existing_start):
                return True, f"Time slot conflicts with existing appointment at {apt['time']}"
        
        return False, "No conflicts"
    
    def suggest_alternative_times(self, date_str, time_str):
        """Suggest alternative time slots if requested time is unavailable"""
        suggestions = []
        requested_time = parser.parse(f"{date_str} {time_str}")
        
        # Try times before and after the requested time
        for offset in [-60, -30, 30, 60, 90, 120]:
            alternative = requested_time + timedelta(minutes=offset)
            alt_date = alternative.strftime('%Y-%m-%d')
            alt_time = alternative.strftime('%H:%M')
            
            # Check if this alternative works
            within_hours, _ = self.is_within_business_hours(alt_date, alt_time)
            has_conflict, _ = self.check_conflicts(alt_date, alt_time)
            
            if within_hours and not has_conflict:
                suggestions.append({
                    'date': alt_date,
                    'time': alt_time,
                    'display': alternative.strftime('%I:%M %p')  # 12-hour format for display
                })
                
                # Return up to 3 suggestions
                if len(suggestions) >= 3:
                    break
        
        return suggestions
    
    def book_appointment(self, appointment_data):
        """Validate and book a new appointment"""
        # Extract data
        date_str = appointment_data.get('date')
        time_str = appointment_data.get('time')
        
        # Validate required fields
        if not date_str or not time_str:
            return {
                'success': False,
                'message': 'Missing date or time information'
            }
        
        # Check business hours
        within_hours, hours_msg = self.is_within_business_hours(date_str, time_str)
        if not within_hours:
            return {
                'success': False,
                'message': hours_msg
            }
        
        # Check conflicts
        has_conflict, conflict_msg = self.check_conflicts(date_str, time_str)
        if has_conflict:
            suggestions = self.suggest_alternative_times(date_str, time_str)
            return {
                'success': False,
                'message': conflict_msg,
                'suggestions': suggestions
            }
        
        # Book the appointment
        appointment = {
            'id': len(self.appointments) + 1,
            'customer_name': appointment_data.get('customer_name', 'Guest'),
            'date': date_str,
            'time': time_str,
            'service': appointment_data.get('service', 'General appointment'),
            'notes': appointment_data.get('notes', ''),
            'booked_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        self.appointments.append(appointment)
        self.save_data()
        
        return {
            'success': True,
            'message': 'Appointment booked successfully!',
            'appointment': appointment
        }
    
    def get_all_appointments(self):
        """Return all appointments"""
        return self.appointments