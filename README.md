# Travel planner

Enter a city, your interests, the number of days and a budget, and get a plan with times.

## The problem it solves

Planning a trip means reading many blogs and joining the pieces into a day that really works. Lists of "top 10 places" ignore how much time and money you have.

**What users run into**

- Top lists are the same for everyone
- Too much is planned for one day
- The budget is noticed only at the end

## Features

- Plans for one to seven days
- With a first day, the plan has real dates and avoids places that are closed on that weekday
- Low, medium or high budget
- Splits a total amount into hotel, food, travel and tickets
- Packing list for the group and the length of the trip
- Relaxed, balanced or packed days
- Fits the group: alone, couple, family, friends or older travellers, with special needs such as vegetarian food
- Download the plan as Markdown and as a calendar file for Google Calendar, Outlook or a phone

## Built with

- Python, Gradio and LangChain 1
- Groq

## How to run it

1. Install [Python](https://www.python.org/downloads/) 3.10 or newer. On Windows, tick "Add python.exe to PATH" in the installer.

2. On this page, click the green **Code** button, then **Download ZIP**. Extract the ZIP file.

3. Open the extracted folder. On Windows, click the address bar, type `cmd` and press Enter. A black window opens in this folder.

4. Install the libraries. This takes a few minutes.

   Windows:

   ```bat
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

   Linux and Mac:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

5. Get a free key at https://console.groq.com/keys. Start the app with your key in place of `your_key`.

   Windows:

   ```bat
   set GROQ_API_KEY=your_key
   python app.py
   ```

   Linux and Mac:

   ```bash
   export GROQ_API_KEY=your_key
   python app.py
   ```

6. Open http://localhost:7860 in your browser.

To stop the app, press Ctrl + C in the black window. Next time, open the black window in the folder again and only run `venv\Scripts\activate` (Linux and Mac: `source venv/bin/activate`) and the start command.

## Settings

| Name | Meaning |
| --- | --- |
| `GROQ_API_KEY` | Key from [console.groq.com](https://console.groq.com) |
| `GROQ_MODEL` | Model name, optional |
| `GRADIO_SHARE` | `True` gives a public link |

## Good to know

The plan is written by a language model. Check opening times and prices before you go.

## License

See [LICENSE](LICENSE).

## Author

Kunal Singh, [github.com/72897](https://github.com/72897)
