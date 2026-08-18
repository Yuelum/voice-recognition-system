import requests
import logging
import accessToken
import pygame
import time
import os


def play_audio(file_path):
    """专门负责播放声音的函数"""
    if not os.path.exists(file_path):
        return
    try:
        pygame.mixer.init()
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.5)
        pygame.mixer.music.unload()  # 播放完必须卸载，否则下次无法覆盖
        pygame.mixer.quit()
    except Exception as e:
        logging.error(f"播放失败: {e}")


def text_to_speech(text):
    """百度语音合成逻辑"""
    if not text or text == "没有找到答案":
        play_audio_text = "抱歉，我没有在库里找到对应的答案"
    else:
        play_audio_text = text

    url = "https://tsn.baidu.com/text2audio"
    payload = {
        "tex": play_audio_text,
        "lan": "zh",
        "ctp": 1,
        "cuid": "9DnBkaGhm7YZwt1GjFi8SLYD9Pm9fK3Y",
        "per": 4,  # 4是丫丫女声
        "spd": 5, "pit": 5, "vol": 5, "aue": 3,
        "tok": accessToken.get_access_token()
    }

    response = requests.post(url, data=payload)

    # 只有拿到正确音频才写入文件
    if 'audio/' in response.headers.get('Content-Type', ''):
        with open("output.mp3", "wb") as f:
            f.write(response.content)
        logging.info("音频生成成功，已保存为 output.mp3")
        # 注意：播放统一由 run.py 的 play 模块负责，此处不再重复播放
    else:
        logging.error(f"语音合成失败: {response.text}")






