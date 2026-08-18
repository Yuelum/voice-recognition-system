import pandas as pd
from difflib import SequenceMatcher

def findAnswer(excel_path, question):
    """
    根据输入的问题，在Excel文件中查找最相似的问题并返回对应的答案。

    参数:
    excel_path (str): 包含问题和答案的Excel文件路径。
    question (str): 用户提出的问题。

    返回:
    str: 找到的最相似问题的答案，如果没有找到相似度超过阈值的问题，则返回"没有找到答案"。
    """
    # 读取Excel文件，假设文件中有'问题'和'答案'两列
    df = pd.read_excel(excel_path)

    # 初始化变量，用于存储最相似的问题、答案和相似度
    most_similar_question = None  # 存储最相似的问题
    most_similar_answer = None    # 存储最相似问题的答案
    highest_similarity = 0        # 存储最高的相似度值

    # 遍历Excel文件中的每一行数据
    for index, row in df.iterrows():
        # 使用SequenceMatcher计算输入问题与当前行问题的相似度
        similarity = SequenceMatcher(None, question, row['问题']).ratio()

        # 如果当前相似度高于之前记录的最高相似度，则更新最相似的问题和答案
        if similarity > highest_similarity:
            highest_similarity = similarity
            most_similar_question = row['问题']
            most_similar_answer = row['答案']

    # 判断最高相似度是否超过设定的阈值（0.5）
    if highest_similarity > 0.5:
        # 如果超过阈值，返回最相似问题的答案
        return most_similar_answer
    else:
        # 如果未超过阈值，返回提示信息
        return "没有找到答案"

#TODO 测试 测试结束 删除
#excel_path = 'QAdata.xlsx'
#question = "你是谁"
#answer = findAnswer(excel_path, question)
#print(f"找到的答案是: {answer}")
