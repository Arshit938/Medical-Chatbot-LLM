# 🏥 Medical Chatbot (Eva)

A **medical chatbot** built using **Django**, **LangChain**,
**OpenAI-compatible LLMs**, and **JavaScript/HTML**.\
The chatbot, named **Eva**, can engage in general chat, answer
disease-related queries, give medical advice, and suggest possible
conditions based on symptoms.

⚠️ **Disclaimer:** This project is for **educational purposes only** and
should not be considered a replacement for professional medical advice.

------------------------------------------------------------------------

## 🚀 Features

-   **General Chat** -- Handles casual conversations.\
-   **Disease Information** -- Provides detailed analysis on specific
    diseases.\
-   **Medical Advice** -- Suggests precautions, prescriptions, and
    severity assessment.\
-   **Symptom Analysis** -- Identifies possible diseases from listed
    symptoms.\
-   **Conversational Context** -- Maintains history to give contextual
    responses.

------------------------------------------------------------------------

## 🛠️ Tech Stack

-   **Backend:** Django (Python)\
-   **AI/LLM:** LangChain + Groq API (LLaMA models)\
-   **Frontend:** JavaScript, HTML, CSS\
-   **API:** Django REST API for chatbot interaction

------------------------------------------------------------------------

## 📂 Project Structure

    medical-chatbot/
    │── chatbot/               # Django app for chatbot logic
    │   ├── views.py           # API endpoints
    │   ├── models.py          # Conversation history storage
    │   ├── chat_response.py   # ChatResponse class (LLM integration)
    │── templates/             # Frontend HTML files
    │── static/                # JS/CSS files for chatbot UI
    │── manage.py              # Django project entrypoint
    │── requirements.txt       # Python dependencies
    │── README.md              # Project documentation

------------------------------------------------------------------------

## ⚙️ Installation & Setup

1.  **Clone the repository**

``` bash
git clone https://github.com/your-username/medical-chatbot.git
cd medical-chatbot
```

2.  **Create virtual environment & install dependencies**

``` bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

3.  **Set up environment variables** Create a `local.json` file to store
    your API key:

``` json
{
  "groq_api_key": "your_groq_api_key_here"
}
```

4.  **Run Django server**

``` bash
python manage.py migrate
python manage.py runserver
```

5.  **Access the chatbot** Open in browser: <http://127.0.0.1:8000>

------------------------------------------------------------------------

## 💬 API Endpoint

-   **POST** `/chat/`\
    Request Body:

    ``` json
    {
      "query": "I have been coughing a lot for 2 weeks",
      "conversation_id": 1
    }
    ```

    Response:

    ``` json
    {
      "message": "You are suffering from Bronchitis..."
    }
    ```

------------------------------------------------------------------------

## 📸 Demo

(Add screenshots or GIF of chatbot UI here)

------------------------------------------------------------------------

## 🙌 Contribution

1.  Fork the repo\
2.  Create a new branch (`feature-xyz`)\
3.  Commit your changes\
4.  Create a Pull Request

------------------------------------------------------------------------

## 📜 License

This project is licensed under the **MIT License**.
