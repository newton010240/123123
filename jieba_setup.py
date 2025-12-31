import jieba
import os

# === 設定路徑（請根據你的實際位置修改） ===
BASE_DIR = r"C:\Users\murph\OneDrive\桌面\我的華語工具"  # 你的資料夾
DICT_BIG = os.path.join(BASE_DIR, "dict.txt.big")         # 繁體大字典
USER_DICT = os.path.join(BASE_DIR, "user_dict.txt")       # 教材專用詞典

print("=== 初始化 jieba 環境（符合講義要求） ===\n")

# 1. 載入繁體大字典
if os.path.exists(DICT_BIG):
    jieba.set_dictionary(DICT_BIG)
    print(f"[成功] 已載入繁體大字典：{DICT_BIG}")
else:
    print(f"[警告] 找不到 dict.txt.big，請放到：{DICT_BIG}")

# 2. 載入 user_dict（教材專用詞）
if os.path.exists(USER_DICT):
    jieba.load_userdict(USER_DICT)
    print(f"[成功] 已載入教材專用詞典：{USER_DICT}")
else:
    print(f"[資訊] 找不到 user_dict.txt（可先略過，或從 VOC 產生）")

# 3. 關閉 HMM（講義強調：猜比漏更危險）
# 注意：jieba.cut() 預設 HMM=True，所以我們要明確關閉
print("[設定] HMM 已關閉（使用 lcut(text, HMM=False)）")

# 測試分詞
test_text = "今天天氣很好，我和朋友去公園玩，還吃了很好吃的冰淇淋。"
print("\n=== 測試分詞（HMM=False） ===")
words = jieba.lcut(test_text, HMM=False)
print("分詞結果：")
print(" / ".join(words))