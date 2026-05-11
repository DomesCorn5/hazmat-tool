def check_hazmat_class5():
    print("--- 危険物 第5類（自己反応性物質）判定ツール ---")
    
    # 品名と指定数量のデータ
    data = {
        "有機過酸化物": 10,
        "硝酸エステル類": 10,
        "ニトロ化合物": 200,
        "ニトロソ化合物": 200,
        "アゾ化合物": 200,
        "ヒドラジンの誘導体": 200,
        "ヒドロキシルアミン": 100,
        "ヒドロキシルアミン塩類": 100
    }

    item = input("品名を入力（例：有機過酸化物）: ")

    if item in data:
        amount = float(input(f"{item}の数量を入力(kg): "))
        limit = data[item]
        ratio = amount / limit
        
        print("-" * 30)
        print(f"【判定結果】")
        print(f"指定数量の倍率: {ratio:.2f}倍")
        
        if ratio >= 1:
            print("⚠️ 消防法上の規定数量に達しています！")
        else:
            print("✅ 規定数量未満です。")
            
        print("\n【性質と消火方法】")
        print("・性質：内部に酸素を含むため、加熱や衝撃で激しく燃焼・爆発します。")
        print("・消火：大量の水での冷却消火のみ有効。窒息消火は効果がありません！")
    else:
        print("その品名はデータにありません。")

# 実行
check_hazmat_class5()