import os
from dotenv import load_dotenv
load_dotenv('../.env')  # 加载环境变量
def get_config():
    return {
        'input': os.getenv('INPUT_VALUE', '5'),
        'api_key': os.getenv('API_KEY')  # 敏感信息从环境变量读取
    }
