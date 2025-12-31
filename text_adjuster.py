import jieba
import pandas as pd
import os

print("=== 文本調整器（第一版） ===\n")
print("功能：標出超綱詞 + 簡單替換建議\n")

# 路徑設定（你的實際位置）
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

# 目標難度（可改）
target_rank = 2  # 1=入門, 2=基礎, 3=一般
target_score = target_rank * 10000 + 9999

# 簡單替換字典（可自行擴充）
simple_replace = {
    '極其': '很',
    '龐大': '大',
    '優質': '好',
    '迅速': '快',
    '喜愛': '喜歡',
    '品嚐': '吃',
    '量子電腦': '電腦',  # 範例：超綱專有名詞換簡單詞
    # 加更多你常教的詞...
}

# 輸入課文
text = input("請貼上一段課文：\n")

# 分詞
words = jieba.lcut(text, HMM=False)
print("\n原分詞：")
print(" / ".join(words))
print()

# 找出超綱詞 + 建議替換
super_words = []
adjusted_words = []
for word in words:
    if word.strip() == '':
        adjusted_words.append(word)
        continue
    
    if word in difficulty:
        score = difficulty[word]
        if score > target_score:
            super_words.append((word, score))
            # 建議替換
            if word in simple_replace:
                adjusted_words.append(simple_replace[word])
                print(f"超綱詞 '{word}' → 建議換成 '{simple_replace[word]}'")
            else:
                adjusted_words.append(word)
                print(f"超綱詞 '{word}' → 暫無簡單替換，保留原詞")
        else:
            adjusted_words.append(word)
    else:
        super_words.append((word, -1))
        adjusted_words.append(word)
        print(f"未收錄詞 '{word}' → 可能是新詞，保留原詞")

# 輸出調整後文章
adjusted_text = ''.join(adjusted_words)
print("\n調整後文章（簡單替換版）：")
print(adjusted_text)

# 產生 GPT 改寫提示詞（可直接複製給 AI）
if super_words:
    print("\n=== 可複製給 GPT 的改寫提示詞 ===")
    print("你是一位專業華語教材設計師，請幫我把下面這段課文調整成適合「基礎級」難度（目標：不要出現一般級之後才學的詞）。")
    print("原則：不改變原意，只替換或解釋超綱詞，保持自然流暢。")
    print("超綱詞清單（首次出現位置）：")
    for w, s in super_words:
        if s == -1:
            print(f"- {w} (未收錄)")
        else:
            print(f"- {w} (分數 {s})")
    print("\n原文：")
    print(text)
    print("\n請給出調整後版本，並說明每個改動原因。")
else:
    print("\n恭喜！這段課文沒有明顯超綱詞～")

print("\n調整完成！")
input("按 Enter 結束...")