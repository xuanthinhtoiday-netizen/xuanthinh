import google.generativeai as genai
import os
import re
import json
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GENAI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash") # Dùng bản flash cho nhanh

def analyze_article(text):
    prompt = f"""
Bạn là một chuyên gia kiểm chứng thông tin vui vẻ, đáng yêu.
Hãy phân tích bài báo dưới đây và trả về kết quả dưới dạng JSON.

Yêu cầu:
- trust_score: số nguyên từ 0-100.
- explanation: tóm tắt 2-3 câu giải thích tại sao tin này tin được hoặc không (bằng tiếng Việt, phong cách thân thiện).
- red_flags: danh sách các điểm bất thường cụ thể tìm thấy (bằng tiếng Việt).

Bài báo:
{text[:3000]}

Chỉ trả về duy nhất định dạng JSON.
"""
    response = model.generate_content(prompt)
    raw = response.text
    # Tìm kiếm JSON trong phản hồi của AI
    match = re.search(r"\{.*\}", raw, re.DOTALL)
    if match:
        return json.loads(match.group())
    else:
        raise Exception("AI không trả về đúng định dạng JSON.")