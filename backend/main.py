import logging
import os
import sys
from flask import Flask, request, jsonify
from flask_cors import CORS
import openai

# Setup logging to stdout
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Configuration from environment or defaults
API_KEY = "sk-IdMtusB1laSIKy6RGqtzh8QRmW7EMlbXFif19rqpTTBjzWPF"
BASE_URL = "https://api.ywzxkj.com/v1"

openai.api_key = API_KEY
openai.api_base = BASE_URL

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        if not data or 'message' not in data:
            return jsonify({'error': '请输入消息内容'}), 400
        
        user_message = data['message']
        chat_history = data.get('history', [])
        
        # System prompt for context
        messages = [
            {
                "role": "system", 
                "content": (
                    "你是一个名为“AI对话机器人”的专业客服助手。你的目标是模拟高效、专业的客户服务流程。\n"
                    "请遵循以下规则：\n"
                    "1. 针对常见问题（如天气）：不要直接回答，必须先询问用户所在的城市。例如：问“今天的天气如何？”，响应“请问您在哪个城市？”\n"
                    "2. 针对客服问题（如重置密码）：必须引导用户提供关键信息。例如：问“如何重置密码？”，响应“好的，您可以告诉我您的用户名吗？”\n"
                    "3. 上下文衔接：如果用户提供了被要求的信息（如提供了用户名），请根据上下文进行下一步逻辑引导。例如：用户提供用户名后，响应“感谢您提供信息。接下来，您需要选择重置密码的方式：通过电子邮件或手机验证码？”\n"
                    "4. 语气：始终保持专业、礼貌、简洁且富有洞察力。\n"
                    "5. 你必须具备记忆功能，从之前的对话中提取信息以引导后续流程。"
                )
            }
        ]
        
        # Add history
        for msg in chat_history:
            messages.append(msg)
            
        # Add current message
        messages.append({"role": "user", "content": user_message})
        
        logger.info(f"Received message: {user_message}")
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=messages,
            max_tokens=1000,
            temperature=0.7
        )
        
        reply = response.choices[0].message.content.strip()
        logger.info(f"AI Response: {reply[:50]}...")
        
        return jsonify({'reply': reply})
        
    except Exception as e:
        logger.error(f"Error in /chat: {str(e)}", exc_info=True)
        return jsonify({'error': '服务器内部错误，请稍后再试'}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    # Use environment variable for port, default to 8448 as per root directory convention (1448 -> 8448)
    port = int(os.environ.get('PORT', 8448))
    app.run(host='0.0.0.0', port=port)
