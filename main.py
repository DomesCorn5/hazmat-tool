def check_hazmat():
    print("--- 危険物 指定数量計算ツール ---")
    
    # データの定義（品名: [指定数量, 単位]）
    data = {
        "ガソリン": 200,
        "灯油": 1000,
        "軽油": 1000,
        "重油": 2000,
        "黄リン": 20,
        "リチウム": 10
    }

    item = input("品名を入力（ガソリン/灯油/黄リンなど）: ")
    
    if item in data:
        amount = float(input(f"{item} の数量を入力(Lまたはkg): "))
        limit = data[item]
        ratio = amount / limit
        
        print("-" * 30)
        print(f"【判定結果】")
        print(f"指定数量の {ratio} 倍です。")
        
        if ratio >= 1:
            print("⚠️ 消防法の規制対象になります！")
        else:
            print("✅ 規定量以下です。")
    else:
        print("その品名はまだ登録されていません。")

# 実行
check_hazmat()