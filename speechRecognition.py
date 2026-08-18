import os
import logging
import json
import base64
import requests
import accessToken  # 导入刚才写的用来获取 Token 的模块

# 配置日志
logging.basicConfig(level=logging.INFO)


def speech_recognition(filePath):
    print(f"path: {filePath}")

    # 检查录音文件是否存在
    if not os.path.exists(filePath):
        logging.error(f"录音文件 {filePath} 不存在")
        return False

    # 检查文件大小
    if os.path.getsize(filePath) == 0:
        logging.error(f"录音文件 {filePath} 为空")
        return False

    print(f"开始识别 {filePath}")

    try:
        # 读取录音文件
        with open(filePath, 'rb') as f:
            audio_data = f.read()

        # 获取百度 AI 平台 Access Token
        access_token = accessToken.get_access_token()
        if not access_token:
            logging.error("获取 Access Token 失败，终止识别")
            return False

        url = "https://vop.baidu.com/server_api"

        # 封装请求体
        payload = json.dumps({
            "format": "wav",
            "rate": 16000,
            "channel": 1,
            "cuid": "98dfKaGha7YZvtlGJi8SLFD9u9nKV3V",  # 用户可以自定义串号
            "token": access_token,
            "len": len(audio_data),
            "speech": base64.b64encode(audio_data).decode('utf-8'),
            "dev_pid": 1537  # 1537 表示普通话输入
        }, ensure_ascii=False)

        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }

        # 发送 POST 请求
        response = requests.request("POST", url, headers=headers, data=payload.encode('utf-8'))
        response.raise_for_status()  # 抛出 HTTP 异常

        if response.status_code == 200:
            result = response.json()
            if result.get('err_no') == 0:
                return result['result'][0]
            else:
                logging.error(f"语音识别失败：{result['err_msg']}")
                return False

    except Exception as e:
        logging.error(f"语音识别异常: {e}")
        return False


if __name__ == '__main__':
    # 测试代码
    filePath = "output.wav"
    text = speech_recognition(filePath)
    print(f"识别结果: {text}")
