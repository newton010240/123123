import jieba
import pandas as pd
import os
import re

print("=== 文字分析器（超綱檢測 + 首次出現位置） - 改良版 ===\n")

# === 設定路徑（請確認你的實際位置） ===
BASE_DIR = r"C:\Users\murph\OneDrive\桌面\我的華語工具"
VOCAB_FILE = os.path.join(BASE_DIR, "vocab_by_level.csv")
DICT_BIG = os.path.join(BASE_DIR, "dict.txt.big")
USER_DICT = os.path.join(BASE_DIR, "user_dict.txt")

# 1. 初始化 jieba（完全符合講義）
if os.path.exists(DICT_BIG):
    jieba.set_dictionary(DICT_BIG)
    print("[jieba] 已載入繁體大字典")
if os.path.exists(USER_DICT):
    jieba.load_userdict(USER_DICT)
    print("[jieba] 已載入教材專用詞典")
print("[jieba] HMM=False 已關閉\n")

# 2. 載入詞表
try:
    df = pd.read_csv(VOCAB_FILE, encoding='utf-8-sig')
    print(f"[詞表] 載入成功！總共 {len(df)} 個詞\n")
except Exception as e:
    print("詞表載入失敗：", e)
    input("按 Enter 結束...")
    exit()

# 建立難度字典
difficulty = {}
for _, row in df.iterrows():
    word = str(row['word'])
    rank = int(row.get('level_rank', 0))
    book = int(row.get('book_num', 0))
    lesson = int(row.get('lesson_num', 0))
    score = rank * 10000 + book * 100 + lesson
    difficulty[word] = (score, row['level'], row['book'], row['lesson'])

# 目標難度（可自行修改）
target_rank = 2  # 1=入門, 2=基礎, 3=一般
target_score = target_rank * 10000 + 9999
print(f"目前目標難度：{target_rank}級（分數上限：{target_score}）\n")

# 簡單替換字典（可擴充）
simple_replace = {
    '極其': '很',
    '龐大': '大',
    '優質': '好',
    '迅速': '快',
    '喜愛': '喜歡',
    '品嚐': '吃',
    '量子電腦': '電腦',
    # 加更多你常教的詞...
}

# 輸入課文
text = input("請貼上一段新課文：\n")

# 分詞（HMM=False）
words = jieba.lcut(text, HMM=False)
print("\n分詞結果：")
print(" / ".join(words))
print()

# 過濾標點 + 分析
print("=== 超綱檢測與首次出現報告 ===")
super_words = []
adjusted_words = []
punctuation_pattern = re.compile(r'^[\u3000-\u303F\uFF00-\uFFEF，。！？、；：「」()[]{}]+$')

for word in words:
    # 跳過純標點（不再當成未收錄詞）
    if punctuation_pattern.match(word):
        adjusted_words.append(word)
        continue
    
    # 跳過空字串
    if not word.strip():
        continue

    if word in difficulty:
        score, level, book, lesson = difficulty[word]
        if score > target_score:
            status = "超綱（晚於目標難度）"
            super_words.append((word, score))
            # 嘗試簡單替換
            replace_with = simple_replace.get(word, word)
            adjusted_words.append(replace_with)
            if replace_with != word:
                print(f"超綱詞 '{word}' → 建議替換為 '{replace_with}'")
            else:
                print(f"超綱詞 '{word}' → 暫無簡單替換，保留原詞")
        else:
            status = "合綱"
            adjusted_words.append(word)
        print(f"{word:10} → {status} | 首次：{level} {book}冊 {lesson}課 (分數: {score})")
    else:
        super_words.append((word, -1))
        adjusted_words.append(word)
        print(f"{word:10} → 未收錄（可能是新詞或超綱）")

# 輸出調整後文章（簡單替換版）
adjusted_text = ''.join(adjusted_words)
print("\n調整後文章（簡單替換版）：")
print(adjusted_text)

# 產生 GPT 改寫提示詞
if super_words:
    print("\n" + "="*60)
    print("可直接複製給 GPT/Claude 的改寫提示詞（專業版）")
    print("="*60)
    print("""你是一位專業華語教材編寫專家，請幫我把下面這段課文調整成適合「基礎級」學習者（目標：避免使用一般級之後才學的詞彙）。
原則：
- 不改變原意，只替換或解釋超綱詞，保持句子自然流暢。
- 優先用基礎級已學過的詞彙。
- 如果無法替換，請在該詞後加簡單注釋（如 (意思：...)）。
- 保留原文結構和語氣。

超綱詞/未收錄詞清單（請全部處理）：
""")
    for w, s in super_words:
        if s == -1:
            print(f"- {w} （未收錄，可能為新詞）")
        else:
            print(f"- {w} （首次出現分數：{s}，超出基礎級）")
    print("\n原文：")
    print(text)
    print("\n請給出調整後完整版本，並逐一說明每個改動的原因。")
else:
    print("\n恭喜！這段課文沒有明顯超綱詞，適合基礎級使用～")

print("\n分析完成！")
input("按 Enter 結束...")