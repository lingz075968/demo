from utils.helper import process_data
from config.settings import get_config

def run():
    config = get_config()
    result = process_data(config['input'])
    print(f"最终结果: {result}")

if __name__ == "__main__":
    run()
