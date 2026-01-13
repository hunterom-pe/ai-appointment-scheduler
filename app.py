from flask import Flask, render_template, request, jsonify
from scheduler import Scheduler
from ai_handler import AIHandler
import os

app = Flask(__name__)

# Initialize our scheduler and AI handler
scheduler = Scheduler()
ai_handler = AIHandler(use_ollama=True, model="llama3.2")

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/book', methods=['POST'])
def book_appointment():
    """Handle appointment booking requests"""
    try:
        # Get the user's natural language message
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({
                'success': False,
                'message': 'Please provide a message'
            })
        
        # Step 1: Use AI to parse the natural language request
        print(f"User message: {user_message}")
        appointment_data = ai_handler.parse_appointment_request(
            user_message, 
            scheduler.get_all_appointments()
        )
        
        if not appointment_data:
            return jsonify({
                'success': False,
                'message': 'Sorry, I could not understand your request. Please try again.'
            })
        
        print(f"Parsed data: {appointment_data}")
        
        # Step 2: Attempt to book the appointment
        result = scheduler.book_appointment(appointment_data)
        
        # Step 3: If successful, generate a friendly confirmation
        if result['success']:
            confirmation = ai_handler.generate_confirmation_message(
                result['appointment']
            )
            result['confirmation'] = confirmation
        
        return jsonify(result)
    
    except Exception as e:
        print(f"Error in book_appointment: {e}")
        return jsonify({
            'success': False,
            'message': f'An error occurred: {str(e)}'
        })

@app.route('/appointments', methods=['GET'])
def get_appointments():
    """Get all booked appointments"""
    try:
        appointments = scheduler.get_all_appointments()
        return jsonify({
            'success': True,
            'appointments': appointments
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        })

@app.route('/cancel/<int:appointment_id>', methods=['DELETE'])
def cancel_appointment(appointment_id):
    """Cancel an appointment by ID"""
    try:
        # Find and remove the appointment
        appointments = scheduler.get_all_appointments()
        original_length = len(appointments)
        
        scheduler.appointments = [
            apt for apt in appointments 
            if apt.get('id') != appointment_id
        ]
        
        if len(scheduler.appointments) < original_length:
            scheduler.save_data()
            return jsonify({
                'success': True,
                'message': 'Appointment cancelled successfully'
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Appointment not found'
            })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        })

if __name__ == '__main__':
    # Check if API key is set
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("\n⚠️  WARNING: ANTHROPIC_API_KEY environment variable not set!")
        print("Please set it before running the app:")
        print("export ANTHROPIC_API_KEY='your-api-key-here'\n")
    
    # Run the Flask app
    app.run(debug=True, port=5000)