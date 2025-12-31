import jieba
import pandas as pd
import os
import random

print("=== 克漏字選擇題生成器（第一版） ===\n")
print("只挖合綱詞，不挖超綱或未收錄詞\n")

# === 設定路徑（你的實際位置） ===
BASE_DIR = r"C:\Users\murph\OneDrive\桌面\我的華語工具"
VOCAB_FILE = os.path.join(BASE_DIR, "vocab_by_level.csv")
DICT_BIG = os.path.join(BASE_DIR, "dict.txt.big")
USER_DICT = os.path.join(BASE_DIR, "user_dict.txt")

# 初始化 jieba（完全符合講義）
if os.path.exists(DICT_BIG):
    jieba.set_dictionary(DICT_BIG)
if os.path.exists(USER_DICT):
    jieba.load_userdict(USER_DICT)
print("[jieba] HMM=False 已關閉\n")

# 載入詞表
df = pd.read_csv(VOCAB_FILE, encoding='utf-8-sig')
difficulty = {}
for _, row in df.iterrows():
    word = str(row['word'])
    rank = int(row.get('level_rank', 0))
    book = int(row.get('book_num', 0))
    lesson = int(row.get('lesson_num', 0))
    score = rank * 10000 + book * 100 + lesson
    difficulty[word] = score

# 目標難度（基礎級）
target_rank = 2
target_score = target_rank * 10000 + 9999

# 輸入課文
text = input("請貼上一段課文（將自動挖合綱詞出克漏字）：\n")

# 分詞
words = jieba.lcut(text, HMM=False)

# 找出所有合綱詞（可挖洞的候選）
candidate_words = []
for word in set(words):
    if len(word.strip()) < 2:
        continue
    if word in difficulty and difficulty[word] <= target_score:
        candidate_words.append(word)

print(f"\n找到 {len(candidate_words)} 個可挖的合綱詞")

# 隨機挑 N 個挖洞
num_blanks = min(5, len(candidate_words))  # 最多挖 5 個
if num_blanks == 0:
    print("這段課文沒有足夠合綱詞可挖～")
else:
    blanks = random.sample(candidate_words, num_blanks)
    print("本次挖洞詞：", "、".join(blanks))

    # 產生克漏字文章
    cloze_text = text
    answers = []
    for i, word in enumerate(blanks, 1):
        cloze_text = cloze_text.replace(word, f"({i})", 1)  # 只取代第一次出現
        answers.append(f"({i}) {word}")

    print("\n克漏字文章：")
    print(cloze_text)
    print("\n答案：")
    for ans in answers:
        print(ans)

    print("\n克漏字生成完成！")
    input("按 Enter 結束...")