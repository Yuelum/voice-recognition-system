# 导入第三方 pyaudio 音频录制库，用于音频输入输出操作
import pyaudio
# 导入 wave 库，用于处理 WAV 格式的音频文件
import wave

# 设置音频格式为 16 位整数 (paInt16)
FORMAT = pyaudio.paInt16
# 设置声道数为 1 （单声道）
CHANNELS = 1
# 设置采样率为 16000Hz
RATE = 16000
# 设置每次读取的音频帧数为 1024（数据块大小）
CHUNK = 1024
# 设置录音时长为 10 秒
RECORD_SECONDS = 10
# 设置输出的 WAV 文件名为 "output.wav"
WAVE_OUTPUT_FILENAME = "output.wav"


def question_rec(file_name):
    """
    录音函数
    :param file_name: 文件名
    :return:
    """
    # 创建 pyaudio 对象
    audio = pyaudio.PyAudio()

    # 打开音频输入流
    stream = audio.open(format=FORMAT,
                        channels=CHANNELS,
                        rate=RATE,
                        input=True,
                        frames_per_buffer=CHUNK)

    print("开始录音，请说出你的问题...")
    frames = []  # 创建一个空列表，用于存储录音数据

    # 循环读取音频数据
    for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
        data = stream.read(CHUNK)
        frames.append(data)

    print("录音结束！")

    # 停止音频流
    stream.stop_stream()
    # 关闭音频流
    stream.close()
    # 终止 PyAudio 对象
    audio.terminate()

    # 保存录音文件
    wave_file = wave.open(file_name, 'wb')  # 创建一个 WAV 文件对象
    wave_file.setnchannels(CHANNELS)  # 设置声道数
    wave_file.setsampwidth(audio.get_sample_size(FORMAT))  # 设置采样宽度
    wave_file.setframerate(RATE)  # 设置采样率
    wave_file.writeframes(b''.join(frames))  # 写入数据
    wave_file.close()  # 关闭文件


if __name__ == '__main__':
    # 测试代码
    question_rec(WAVE_OUTPUT_FILENAME)
