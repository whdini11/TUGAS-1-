capacity = 45

items = [
    {"kode": "B1", "nama": "Kompor Portable",      "berat": 10, "profit": 70},
    {"kode": "B2", "nama": "Panci Besar",          "berat": 8,  "profit": 90},
    {"kode": "B3", "nama": "Wajan Besar",          "berat": 8,  "profit": 85},
    {"kode": "B4", "nama": "Tabung Gas Kecil",     "berat": 9,  "profit": 95},
    {"kode": "B5", "nama": "Pisau & Talenan Set",  "berat": 4,  "profit": 50},
    {"kode": "B6", "nama": "Blender",              "berat": 6,  "profit": 60},
    {"kode": "B7", "nama": "Baskom Stainless",     "berat": 5,  "profit": 40},  
    {"kode": "B8", "nama": "Spatula & Sendok Set", "berat": 3,  "profit": 30},  
    {"kode": "B9", "nama": "Rak Bumbu Mini",       "berat": 6,  "profit": 55},
    {"kode": "B10","nama": "Ember Plastik",        "berat": 7,  "profit": 20},  
]

filtered_items = [item for item in items if item["profit"] >= 45]
n = len(filtered_items)

dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

for i in range(1, n + 1):
    for w in range(capacity + 1):
        if filtered_items[i-1]["berat"] <= w:
            dp[i][w] = max(
                dp[i-1][w],
                filtered_items[i-1]["profit"] + dp[i-1][w - filtered_items[i-1]["berat"]]
            )
        else:
            dp[i][w] = dp[i-1][w]

w = capacity
selected_items = []

for i in range(n, 0, -1):
    if dp[i][w] != dp[i-1][w]:
        selected_items.append(filtered_items[i-1])
        w -= filtered_items[i-1]["berat"]

selected_items.reverse()

print("=" * 60)
print(f"{'Kode':<6}{'Nama':<25}{'Berat (kg)':<12}{'Profit'}")
print("-" * 60)

total_berat = 0
total_profit = 0

for item in selected_items:
    print(f"{item['kode']:<6}{item['nama']:<25}{item['berat']:<12}{item['profit']}")
    total_berat += item["berat"]
    total_profit += item["profit"]

print("-" * 60)
print(f"Total Berat  : {total_berat} kg")
print(f"Total Profit : {total_profit}")
print("=" * 60)