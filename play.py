import pygame
import time
import os


def play_audio(file_path):
    """
    播放指定路径的音频文件，并在播放完成后释放资源。
    :param file_path: 音频文件的路径
    """
    # 检查文件是否存在
    if not os.path.exists(file_path):
        print(f"错误: 音频文件 '{file_path}' 不存在！")
        return

    try:
        # 初始化 pygame mixer 模块
        pygame.init()
        pygame.mixer.init()

        # 加载音频文件
        pygame.mixer.music.load(file_path)
        print(f"成功加载音频文件: {file_path}")

        # 播放音频文件
        pygame.mixer.music.play()
        print("开始播放音频...")

        # 循环检查音乐是否仍在播放
        while pygame.mixer.music.get_busy():
            time.sleep(1)  # 暂停 1 秒，避免过度占用 CPU 资源

        print("音频播放完成。")

    except pygame.error as e:
        print(f"播放音频时发生错误: {e}")
    finally:
        # 释放资源
        pygame.mixer.music.stop()
        pygame.mixer.quit()
        pygame.quit()
        print("资源已释放。")


if __name__ == '__main__':
    # 示例调用
    play_audio("output.mp3")
