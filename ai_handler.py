import json
import requests
from datetime import datetime

class AIHandler:
    def __init__(self, use_ollama=True, model="llama3.2"):
        """
        Initialize AI handler
        use_ollama: If True, uses local Ollama. If False, uses Anthropic API
        model: Ollama model to use (default: llama3.2)
        """
        self.use_ollama = use_ollama
        self.model = model
        self.ollama_url = "http://localhost:11434/api/generate"
    
    def parse_appointment_request(self, user_message, current_appointments):
        """
        Uses AI to parse natural language into structured appointment data
        """
        
        today_date = datetime.now().strftime("%Y-%m-%d")
        
        # Create a prompt that instructs the AI to extract appointment details
        system_instruction = f"""You are an appointment scheduling assistant. Extract appointment details from the user's message and return ONLY valid JSON with no additional text.

Today's date is: {today_date}

Return JSON in this EXACT format with no markdown, no explanation, just the raw JSON:
{{"customer_name": "extracted name or null", "date": "YYYY-MM-DD or null", "time": "HH:MM in 24-hour format or null", "service": "requested service or null", "notes": "any additional information"}}

Rules:
- If the user says "tomorrow", calculate tomorrow's date from today ({today_date})
- If they say "next Tuesday", find the next Tuesday's date
- Convert times like "2pm" or "2 PM" to "14:00" (24-hour format)
- If information is missing, set it to null
- Return ONLY the JSON object, no other text before or after"""

        full_prompt = f"{system_instruction}\n\nUser message: {user_message}\n\nJSON response:"
        
        try:
            if self.use_ollama:
                return self._call_ollama(full_prompt)
            else:
                # Could add Anthropic fallback here later
                return None
                
        except Exception as e:
            print(f"Error calling AI: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def _call_ollama(self, prompt):
        """Call local Ollama API"""
        
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "format": "json"  # This helps Ollama return valid JSON
        }
        
        try:
            print(f"Calling Ollama with model: {self.model}")
            response = requests.post(self.ollama_url, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            response_text = result.get('response', '')
            
            print(f"Ollama raw response: {response_text}")
            
            # Clean up the response - remove markdown code blocks if present
            response_text = response_text.strip()
            if response_text.startswith('```json'):
                response_text = response_text[7:]
            if response_text.startswith('```'):
                response_text = response_text[3:]
            if response_text.endswith('```'):
                response_text = response_text[:-3]
            response_text = response_text.strip()
            
            # Parse the JSON
            appointment_data = json.loads(response_text)
            
            print(f"Parsed appointment data: {appointment_data}")
            return appointment_data
            
        except requests.exceptions.ConnectionError:
            print("Error: Could not connect to Ollama. Make sure Ollama is running!")
            print("Start it with: ollama serve")
            return None
        except json.JSONDecodeError as e:
            print(f"Error parsing JSON from Ollama: {e}")
            print(f"Response was: {response_text}")
            return None
        except Exception as e:
            print(f"Error calling Ollama: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def generate_confirmation_message(self, appointment):
        """
        Uses AI to generate a friendly confirmation message
        """
        
        customer = appointment.get('customer_name', 'Guest')
        date = appointment.get('date', '')
        time = appointment.get('time', '')
        service = appointment.get('service', '')
        
        prompt = f"""Generate a friendly, professional appointment confirmation message in 2-3 sentences.

Appointment details:
- Customer: {customer}
- Date: {date}
- Time: {time}
- Service: {service}

Keep it brief and warm. Return only the confirmation message text, no JSON."""
        
        try:
            if self.use_ollama:
                payload = {
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                }
                
                response = requests.post(self.ollama_url, json=payload, timeout=30)
                response.raise_for_status()
                
                result = response.json()
                confirmation = result.get('response', '').strip()
                
                return confirmation if confirmation else "Your appointment has been confirmed!"
            else:
                return "Your appointment has been confirmed!"
                
        except Exception as e:
            print(f"Error generating confirmation: {e}")
            return "Your appointment has been confirmed!"