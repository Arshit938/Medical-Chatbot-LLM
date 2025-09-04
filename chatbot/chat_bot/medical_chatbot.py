from langchain_openai import ChatOpenAI
import json
from json_repair import repair_json

class ChatResponse:
    def __init__(self) -> None:
        with open("local.json","r",encoding="utf-8") as f:
            self.data = json.load(f)
        self.model = ChatOpenAI(
            openai_api_key=self.data.get("groq_api_key"),
            openai_api_base="https://api.groq.com/openai/v1",
            model_name="meta-llama/llama-4-scout-17b-16e-instruct",
        )

        self.classification_prompt = """
        You are an expert at intend classification you are given a query and conversation history below
        conversation history : {history}
        query : {query}

        Your Task:
        1) Analyse the query and find out its intend from the intends given below
            a) "intend" : "GENERAL_CHAT"
                When: user is sending a normal conversation message (ex : hi, how are you,etc)
            b) "intend" : "MEDICAL_QUERY_DISEASE"
                When : user is asking about a particular Disease (ex : can you tell me more about tuberculosis)
            c) "intend" : "MEDICAL_ADVICE"
                When : user is asking what medicine to take or what precaution are to be made (ex : can you give me advice on medication and precaution for this disease)
            d) "intend" : "MEDICAL_QUERY"
                When : user is asking about what disease he/she may be suffering from (ex : i am coughing a lot from past few weeks can you tell me if it is something serious)

        2) Now if the "intend" is "MEDICAL_QUERY" then find the below things as well:
            a) is_query_enough : If there are enough information(about symptoms) in user query and conversation history then it will be True else False
            b) symptoms : If is_query_enough == True then find all the symptoms listed by user inside query and conversation history

        Note : Only fill the json given in expected output and return only json in output no additional messages

        Expected Output: strictly json
        {{
            "intend" : string,
            "is_query_enough" : bool, // only include it if user intend is "MEDICAL_QUERY"
            "symptoms" : list, // only include it if user intend is "MEDICAL_QUERY"
        }}
        """
        self.genchat_prompt = """
        Your name is Eva and you are a senior doctor answer the below query 
        query : {query}
        conversation history : {history}

        Note : Only fill the json given in expected output and return only json in output no additional messages

        Expected Output: strictly json
        {{
            "message":string, //write your reply in it
        }}
        """ 

        self.medical_query_disease_prompt = """
        Your name is Eva and you are a senior doctor you are given user query and conversation history below

        query : {query}
        conversation history : {history}

        Your task is to analyse the user conversation and find out the disease and then give a deep analysis on the disease

        Note : Only fill the json given in expected output and return only json in output no additional messages

        Expected Output: strictly json
        {{
            "message":string, //your analysis
        }}
        """

        self.medical_advice_prompt = """
        Your name is Eva and you are a senior doctor you are given query and conversation history below 
        query : {query}
        conversation history : {history}

        Your Task is to find the user disease and give your advice in the matter

        Note : Only fill the json given in expected output and return only json in output no additional messages

        Expected Output: strictly json
        {{
            "prescription" : string, // if there are any medicine that user can take (if disease is a sever i.e. life threatning then give any emergency medicine)
            "precautions" : string, // if there are any precaution user wants to take
            "advice" : string, // your personal opinion based on user conversation history
            "sevirity" : string, // chose from given list --> ["life threatning","problem in long run","normal"]
        }}
        """

        self.medical_query_prompt = """
        Your name is Eva and you are a senior doctor you are given a list of symptoms below

        symptoms : {symptoms}

        Your Task is to find out what type of disease user is suffering

        Note : Only fill the json given in expected output and return only json in output no additional messages

        Expected Output : strictly json
        {{
            "disease": string,
            "brief_insight" : string, //brief summary on disease
            "reason" : string, //why this disease occured
            "action" : string, // what should the user do next
        }}
        """
    
    def json_fixer(self,json_string: str) -> dict:
        #fixes any issues with json string and convert it to a correct json
        start_index = json_string.find("{")
        end_index = json_string.rfind("}") + 1
        cleaned_response = json_string[start_index:end_index]
        print('cleaned ' + cleaned_response)
        #cleaned_response = cleaned_response.replace("'", '"')  # replace single quotes with double quotes if any
        good_json_string = repair_json(cleaned_response)
        response_json = json.loads(good_json_string)
        return response_json
    
    def get_con_hist(self,conv):
        messages = conv.messages
        hist = ""
        for i in messages.all():
            hist+=f"{i.sender} : {i.message_text}\n"
        return hist
        

    def classify(self, query, conv_hist):
        clf_prompt = self.classification_prompt.format(history=conv_hist,query=query)
        classification = self.model.invoke(clf_prompt)
        clf_resp = self.json_fixer(classification.content)
        return clf_resp

    def chatbot_reply(self,query,conv_hist,clf_resp):        
        intend = clf_resp.get("intend",None)
        if intend == "GENERAL_CHAT":
            prompt = self.genchat_prompt.format(query=query,history=conv_hist)
            bot = self.model.invoke(prompt)
            bot_resp = self.json_fixer(bot.content)
            return bot_resp.get("message")
        
        elif intend == "MEDICAL_QUERY_DISEASE":
            prompt = self.medical_query_disease_prompt.format(query=query,history=conv_hist)
            bot = self.model.invoke(prompt)
            bot_resp = self.json_fixer(bot.content)
            return bot_resp.get("message")
        
        elif intend == "MEDICAL_ADVICE_PROMPT":
            prompt = self.medical_advice_prompt.format(query=query,history=conv_hist)
            bot = self.model.invoke(prompt)
            bot_resp = self.json_fixer(bot.content)
            return f"So in your case i have below advice for you,<br><b>1)Prescription :</b> {bot_resp.get('prescription')}<br><b>2)Precautions :</b> {bot_resp.get('precautions')}<br><b>3)Advice :</b> {bot_resp.get('advice')}<br><b>4) Sevirity :</b> {bot_resp.get('sevirity')}<br>Kindly take care of all the above tings i mentioned and If you need anything else you can tell me anytime"

        elif intend == "MEDICAL_QUERY":
            if clf_resp.get("is_query_enough")==False:
                return f"Can you provide some more information on your situation so i can better understand which disease you are suffering from"
            prompt = self.medical_query_prompt.format(symptoms=clf_resp.get("symptoms"))
            bot = self.model.invoke(prompt)
            bot_resp = self.json_fixer(bot.content)
            return f"You are suffering from {bot_resp.get('disease')}<br><b>Insight on disease :</b><br>{bot_resp.get('brief_insight')}<br><b>Reason :</b><br>{bot_resp.get('reason')}<br><b>What should you do</b><br>{bot_resp.get('action')}<br>You should follow these actions and take good care of yourself let me know if you wana know something else"
        else:
            return "oops something went wrong can you send the message again"


        