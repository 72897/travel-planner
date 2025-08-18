# 🧳 AI Travel Planner

An AI-powered **Travel Planner** that helps you create a personalized travel itinerary.  
You just choose your **state** and **interested places**, and the chatbot will generate a **day-wise routine with timings** for your trip.  

Built using **Gradio**, **LangChain**, and **Groq LLMs** 🚀

---

## ✨ Features
- 🗺️ Select a state and tourist attractions you want to visit.  
- 🤖 AI chatbot generates a travel routine with time slots.  
- ⏱️ Optimized itinerary for better time management.  
- 🌐 Simple and interactive **Gradio UI**.  
- ⚡ Powered by **LangChain** + **Groq** for smart planning.  

---

## 🛠️ Tech Stack
- [Python 3.10+](https://www.python.org/)  
- [Gradio](https://gradio.app/) – UI framework  
- [LangChain](https://www.langchain.com/) – LLM orchestration  
- [Groq](https://groq.com/) – Fast LLM API  

---

## 📦 Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/travel-planner.git
   cd travel-planner
Create a virtual environment (optional but recommended):

bash
Copy
Edit
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
Install dependencies:

bash
Copy
Edit
pip install -r requirements.txt
Set your Groq API Key in environment variables:

bash
Copy
Edit
export GROQ_API_KEY="your_api_key_here"     # Linux/Mac
setx GROQ_API_KEY "your_api_key_here"       # Windows
🚀 Usage
Run the app:

bash
Copy
Edit
python app.py
This will start a Gradio web app. Open the link in your browser and start planning your trip 🎉.

📁 Project Structure
bash
Copy
Edit
travel-planner/
│── app.py               # Main Gradio app
│── requirements.txt      # Python dependencies
│── README.md             # Project documentation
🔮 Future Enhancements
📍 Add Google Maps integration for directions.

🏨 Suggest hotels and restaurants.

📆 Multi-day planning with budget estimation.

📱 Deploy as a web app / mobile app.

🤝 Contributing
Contributions are welcome!
Feel free to fork this repo, open issues, and submit PRs.

📜 License
This project is licensed under the MIT License.
