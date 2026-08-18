import recording
import speechRecognition
import FindAnswer
import text2speech
import play
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)

filePath = "output.wav"

if __name__ == '__main__':
    # 1. 调取录音模块
    recording.question_rec(filePath)

    # 2. 调取语音识别
    text = speechRecognition.speech_recognition(filePath)
    logging.info(f"识别结果: {text}")

    if text:
        # 3. 调取答案模块（在 Excel 题库中匹配最接近的答案）
        answer = FindAnswer.findAnswer("QAdata.xlsx", text)
        logging.info(f"匹配到的答案: {answer}")

        # 4. 调取语音合成模块（把文本答案变成 MP3）
        text2speech.text_to_speech(answer)

        # 5. 调取播放模块（把 MP3 播出来）
        play.play_audio("output.mp3")
    else:
        logging.error("没有识别到声音，请重新运行程序。")
