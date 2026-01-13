# AI-Powered Appointment Scheduler

An intelligent appointment booking system that uses natural language processing to schedule appointments. Users can book appointments by simply typing requests like "Book me for tomorrow at 2pm" instead of filling out traditional forms.

![Python](https://img.shields.io/badge/python-3.12-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.0.0-green.svg)
![Ollama](https://img.shields.io/badge/AI-Ollama-orange.svg)

## Features

- 🤖 **Natural Language Booking** - Type appointment requests conversationally
- ⏰ **Smart Scheduling** - Automatic conflict detection and business hours validation
- 💡 **Alternative Suggestions** - AI suggests available times when conflicts occur
- 📅 **Real-time Updates** - Live appointment list with instant feedback
- 🎨 **Clean UI** - Modern, responsive web interface
- 💾 **Persistent Storage** - Appointments saved to JSON file
- 🆓 **Runs Locally** - Uses Ollama (free, open-source AI)

## Demo

### Natural Language Examples
```
"Book an appointment for John Smith tomorrow at 2pm for a haircut"
"I need a consultation next Tuesday morning around 10am"
"Schedule Sarah Johnson for Friday at 3:30pm"
```

### Intelligent Features
- Converts "tomorrow" to actual dates
- Parses "2pm" into 24-hour time (14:00)
- Detects double bookings
- Suggests alternative time slots
- Validates business hours

## Technologies Used

**Backend:**
- Python 3.12
- Flask - Web framework
- Ollama (Llama 3.2) - Local AI model for NLP

**Frontend:**
- HTML5/CSS3
- Vanilla JavaScript
- Responsive design

**Data Storage:**
- JSON file system

## Project Structure
```
ai-appointment-scheduler/
├── app.py                 # Flask application & API routes
├── scheduler.py           # Core scheduling logic & validation
├── ai_handler.py          # AI integration (Ollama)
├── appointments.json      # Data storage
├── requirements.txt       # Python dependencies
└── templates/
    └── index.html        # Web interface
```

## Prerequisites

- Python 3.11 or 3.12
- Ollama (for local AI)

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/ai-appointment-scheduler.git
cd ai-appointment-scheduler
```

### 2. Set Up Python Virtual Environment
```bash
python3.12 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Install and Set Up Ollama

**macOS/Linux:**
```bash
# Install Ollama
# Visit: https://ollama.com/download

# Pull the Llama 3.2 model
ollama pull llama3.2

# Verify installation
ollama list
```

**Windows:**
- Download from https://ollama.com/download
- Run the installer
- Open Command Prompt and run: `ollama pull llama3.2`

### 5. Run the Application
```bash
python3 app.py
```

Visit `http://localhost:5000` in your browser.

## Usage

### Booking an Appointment

1. Open the application in your browser
2. Type a natural language request in the booking form
3. Click "Book Appointment"
4. The AI will:
   - Extract customer name, date, time, and service
   - Check for conflicts and business hours
   - Either confirm the booking or suggest alternatives

### Managing Appointments

- **View All Appointments** - Right panel shows all scheduled appointments
- **Cancel Appointments** - Click "Cancel" button on any appointment
- **See Suggestions** - When conflicts occur, click suggested times to auto-fill

## Business Hours

Default business hours (customizable in `appointments.json`):
- Monday-Friday: 9:00 AM - 5:00 PM
- Saturday: 10:00 AM - 2:00 PM
- Sunday: Closed

## Configuration

Edit `appointments.json` to customize:
- Business hours
- Appointment duration (default: 60 minutes)
- Initial appointments

## How It Works

### Architecture

1. **User Input** → Natural language message
2. **AI Processing** → Ollama extracts structured data (name, date, time, service)
3. **Validation** → Scheduler checks business hours and conflicts
4. **Response** → Either confirms booking or suggests alternatives
5. **Storage** → Saves to JSON file
6. **Confirmation** → AI generates friendly confirmation message

### AI Prompt Engineering

The system uses carefully crafted prompts to:
- Parse dates like "tomorrow", "next Tuesday"
- Convert 12-hour to 24-hour time format
- Extract customer names and service types
- Return structured JSON data

## Future Enhancements

- [ ] Email/SMS notifications
- [ ] User authentication
- [ ] Database integration (SQLite/PostgreSQL)
- [ ] Calendar export (.ics files)
- [ ] Multi-staff scheduling
- [ ] Recurring appointments
- [ ] Payment integration
- [ ] Admin dashboard with analytics

## Troubleshooting

**Ollama connection error:**
```bash
# Make sure Ollama is running
ollama serve

# Check installed models
ollama list
```

**Port 5000 already in use:**
```python
# In app.py, change the port:
app.run(debug=True, port=5001)
```

**Virtual environment issues:**
```bash
# Deactivate and recreate
deactivate
rm -rf venv
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Screenshots

1. Screenshot of appointment added.
2. Screenshot of deleting appointment confirtmation.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Author

Hunter Ortega-Mathews - [Your GitHub](https://github.com/hunterom-pe)

## Acknowledgments

- Built with [Ollama](https://ollama.com/) for local AI processing
- Inspired by the need for simpler appointment booking systems
- Created as a learning project for AI integration and prompt engineering

---

**Note:** This project uses local AI (Ollama) and does not send any data to external services. All processing happens on your machine.