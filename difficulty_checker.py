import pandas as pd

# 這裡的路徑改成你實際的詞表檔案位置
# 假設詞表檔案叫 vocab_by_level.csv，也放在桌面同一個資料夾
VOCAB_FILE = "vocab_by_level.csv"  # 如果詞表不在同資料夾，就改成完整路徑，例如 r"C:\Users\你的帳號\Desktop\我的華語工具\vocab_by_level.csv"

print("正在載入詞表...")
try:
    df = pd.read_csv(VOCAB_FILE, encoding='utf-8-sig')
    print(f"詞表載入成功！總共有 {len(df)} 個詞")
except Exception as e:
    print("讀取詞表失敗，請檢查：")
    print("1. 檔案是否存在？檔名是否正確？")
    print("2. 檔案是否用 UTF-8 編碼儲存？")
    print("錯誤訊息：", e)
    input("按 Enter 結束...")
    exit()

def check_word(word):
    match = df[df['word'] == word]
    if match.empty:
        print(f"「{word}」→ 不在詞表中（可能是新詞或超綱）")
    else:
        row = match.iloc[0]
        level = row.get('level', '未知')
        book = row.get('book', '')
        lesson = row.get('lesson', '')
        print(f"「{word}」→ 首次出現於：{level} {book}冊 {lesson}課")

# 測試用
if __name__ == "__main__":
    print("\n=== 測試查詢 ===\n")
    while True:
        word = input("輸入想查的詞（輸入 q 結束）：")
        if word.lower() == 'q':
            break
        check_word(word.strip())