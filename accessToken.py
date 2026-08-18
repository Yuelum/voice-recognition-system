import requests
import logging


API_KEY = "4JKu7Sz8iN7LEcv1mJpb4Kdj"
# 百度 AI 平台的密钥，用于获取 Access Token（换成自己的）
SECRET_KEY = "mUy0ll7tP01Yss6M5P6gE1s378vyIKfc"

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 百度 API 获取 Access Token 的 URL
ACCESS_TOKEN_URL = "https://aip.baidubce.com/oauth/2.0/token"


def get_access_token():
    """
    获取百度 AI 平台的 Access Token
    :return: Access Token 字符串，若失败则返回 None
    """
    try:
        # 构造请求参数
        params = {
            "grant_type": "client_credentials",
            "client_id": API_KEY,
            "client_secret": SECRET_KEY
        }

        # 发送 POST 请求并设置超时时间为 5 秒
        response = requests.post(ACCESS_TOKEN_URL, params=params, timeout=5)

        # 检查 HTTP 状态码
        if response.status_code != 200:
            logger.error(f"请求失败，状态码: {response.status_code}")
            return None

        # 解析 JSON 响应
        data = response.json()

        # 校验响应数据是否包含 access_token
        access_token = data.get("access_token")
        if not access_token:
            logger.error("响应中未找到 access_token 字段")
            return None

        logger.info("成功获取 Access Token")
        return access_token

    except requests.exceptions.RequestException as e:
        logger.error(f"网络请求异常: {e}")
        return None
    except Exception as e:
        logger.error(f"未知异常: {e}")
        return None


if __name__ == '__main__':
    # 测试代码
    token = get_access_token()
    print("测试获取的 Token:", token)
