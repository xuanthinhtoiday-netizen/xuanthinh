#The Brain of project
# analyze.py - Genmini approach 

imnport google.generativeai as genai
iumport os, re, json
from dotenv import load_dotenv

# Load the API key from .env file
load_dotenv()
genai.configure(api_key=os.getenv("GENAI_API_KEY"))

#choose the model to use
model = genai.GenerativeModel("gemini-2.5-flash")

#function to analyze the article
def analyze_article(text):
    # Generate a prompt for the model
    prompt = f"""
    You are a misinformation decetion expert.
    Analyze this article and return a JSON with:
    - trust_score: integer 0-100
    - explanation: 2-3 sentence sumary 
    - red_flags: list of specific issues found 
    
    Article: 
    {text:[3000]}
    
    Return ONLY valid JSON. No extra text.
    """
        #generate a response from the model
        response = model.generate_content(
        prompt 
    )
        #get the raw text from the response
        raw =  response.text
        #search for JSON in the raw text 
        j = re.search(
        r"\{.*\}", 
        raw, 
        re.DOTALL
    ).group()
        return json.loads(j)