🧠 TalentScout Hiring Assistant Chatbot

An AI-powered Hiring Assistant chatbot built to support initial technical screening for candidates applying to technology roles. The assistant collects essential candidate information, dynamically generates technical questions based on the candidate’s declared tech stack, and records responses for human review.

⚠️ This system does not assess, score, or evaluate candidates. It strictly performs structured data collection as part of an initial screening process.

📌 Project Overview

TalentScout Hiring Assistant is a conversational chatbot designed to:
Collect basic candidate details
Understand the candidate’s technical background
Generate relevant technical questions using an LLM
Conduct a step-by-step technical Q&A
Store all responses in a structured JSON format

The project demonstrates:
Prompt engineering
LLM integration (Groq)
Conversation state management
Clean separation of UI, logic, and AI layers

🎯 Key Features
✅ Candidate Information Collection

Full name
Email address (validated)
Phone number (validated)
Years of experience
Current location
Declared tech stack

✅ Dynamic Technical Question Generation

Uses Groq-hosted LLMs

Questions tailored to:
Candidate’s tech stack
Experience level
Generates 4–5 questions per interview

✅ Step-by-Step Technical Interview
Questions asked one at a time
Candidate answers collected sequentially
Maintains full conversational context

✅ Structured Output
Final result stored as JSON

Includes:
Candidate profile
Technical questions asked

Candidate answers
JSON files saved locally for later review

✅ Graceful Exit Handling
Supports exit keywords (exit, quit, bye, etc.)
Ends conversation cleanly


talentscout-hiring-assistant/
│
├── app.py                     # Streamlit UI
├── requirements.txt
├── README.md
├── .env
│
├── core/
│   ├── schema.py              # Pydantic data models
│   └── logic.py               # Conversation flow & state handling
│
├── llm/
│   └── llm_utils.py           # Groq LLM integration & prompts
│
├── config/
│   └── exit_words.py          # Conversation exit keywords
│
└── outputs/
    └── screening_result_userid.json  #saved responses
    


⚙️ Installation & Setup

1️⃣ Clone the Repository
git clone <your-repo-link>
cd talentscout-hiring-assistant

2️⃣ Create Virtual Environment (Recommended)
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Set Environment Variables
Create a .env file in the project root:
GROQ_API_KEY = "your_groq_api_key_here"


▶️ Running the Application
streamlit run app.py

Open your browser at:
http://localhost:8501





🗂️ Output Format (Example)
{
  "candidate_profile": {
    "full_name": "Geeta Pandey",
    "email": "geeta@gmail.com",
    "phone": "9876543210",
    "years_of_experience": 2,
    "location": "Bangalore"
  },
  "technical_screening": {
    "tech_stack": ["Python", "Django"],
    "technical_questions": {
      "General": [
        "What is Python?",
        "Explain Django middleware."
      ]
    },
    "technical_answers": {
      "General": [
        "Python is a high-level programming language...",
        "Middleware is a request-response layer..."
      ]
    }
  }
}



🧩 Prompt Design

The prompt design was approached iteratively, with a focus on clarity, control, and alignment with the screening objective.

For information gathering, prompts were designed to:
Ask for one category of information at a time (personal details, experience, tech stack, etc.)
Explicitly avoid assumptions or inference by instructing the model to rely only on user-provided input
Keep responses concise so that user inputs could be captured reliably by the application logic

For technical question generation, the prompt:
. Defined the model’s role as a technical screening assistant
. Used the candidate’s declared tech stack and years of experience as inputs
. Instructed the model to generate only questions, without answers or evaluation
. Applied constraints on relevance and difficulty to ensure consistency across different tech stacks

In addition to backend prompt design, prompt-based assistance was also used during development to refine the Streamlit UI flow, particularly for:
1. Structuring the conversational chat interface
2. Managing session state across multiple interaction steps
3. Ensuring that the assistant proactively initiates the interview instead of waiting for user input
4. These prompts were used as guidance for implementation and refinement, while the final UI behavior and logic integration were implemented and adjusted manually to fit the overall architecture.

Overall, prompt usage focused on guiding behavior and reducing ambiguity, rather than generating full solutions, allowing the system to remain deterministic, explainable, and aligned with the assignment’s requirements.



⚙️ Challenges & Solutions

1. Controlling Flow of Conversation.
Challenge:
First, the state management during the interactions between users made interaction with a multi-step interview (personal details - tech stack - technical questions - answers) complex.

Solution:
The discussion was divided into distinct phases and each of the phases was charged with the responsibility of processing one category of input. Intermediate data was stored in a central state object in order to keep the chatbot in context and to make the logic readable and modular.


2. Entering Data without interrupting the chat.
Challenge:
The schema validation on Pydantic created errors on the runtime on invalid data firstly, when the user tried to input incorrect details (an email addressed incorrectly or a phone number form), and this cut off the chat.

Solution:
Validation was transferred to the point of entry of the field and the exceptions were reported directly. The chatbot does not give the user the feeling that it has failed but it gives a friendly error message and requests the user to reenter the information which is a good conversational experience.


3. The Reliable Parsing of LLM Outputs.
Challenge:
The language model tended to come up with explanatory text or headers when it was coming up with the technical questions and this would disrupt the interview process.

Solution:
The questionnaire results were clean up through the filtering of the non-question lines, and standardizing formatting, and the questions were saved. This made sure that it will only ask valid questions and mapping of answers in the correct manner.


4. Eliminating Unintended Candidate Assessment.
Challenge:
The threat of unconsciously venturing into candidate evaluation through comparison of responses or model responses was also a possibility.

Solution:
The system was intentionally created to gather questions and answers but never score, judge and analyze responses. The evaluation of all is purposely left to human reviewers which is also consistent with the ethical concern and requirements of the assignments.


5. Insurance of Data Persistence Reliability.
Challenge:
The need to archive interview findings in a steady flow during a Streamlit based interaction had to deal with the flow of execution and file paths with possible mishaps.

Solution:
To provide stability in the saving of the final structured output, a specific utility was implemented to save data in a familiar folder so that the data could be saved which was done after the interview.