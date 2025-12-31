import os

print("=== 華語教材工具箱 - 主程式 ===\n")
print("1. 超綱檢測與分析 (text_analyzer.py)")
print("2. 文本調整建議 (text_adjuster.py)")
print("3. 生成克漏字練習 (cloze_generator.py)")
print("4. 結束\n")

while True:
    choice = input("請輸入數字選擇功能 (1-4)：").strip()
    
    if choice == '1':
        print("\n執行超綱檢測...\n")
        os.system("python text_analyzer.py")
    
    elif choice == '2':
        print("\n執行文本調整...\n")
        os.system("python text_adjuster.py")
    
    elif choice == '3':
        print("\n執行克漏字生成...\n")
        os.system("python cloze_generator.py")
    
    elif choice == '4':
        print("感謝使用，再見！")
        break
    
    else:
        print("輸入錯誤，請輸入 1-4")