from flask import Flask, render_template, request, redirect
import json
import os
from datetime import date

app = Flask(__name__)

# ملف حفظ البيانات
DATA_FILE = "calories_log.json"

# هدف السعرات
CALORIE_GOAL = 2500

# قاعدة بيانات الأكل
FOOD_DB = {
    "بيض": {"calories": 155, "protein": 13, "carbs": 1.1, "fat": 11},
    "أرز": {"calories": 130, "protein": 2.7, "carbs": 28, "fat": 0.3},
    "صدر فراخ": {"calories": 165, "protein": 31, "carbs": 0, "fat": 3.6},
    "خبز": {"calories": 265, "protein": 9, "carbs": 49, "fat": 3.2},
    "موز": {"calories": 89, "protein": 1.1, "carbs": 23, "fat": 0.3},
    "تفاح": {"calories": 52, "protein": 0.3, "carbs": 14, "fat": 0.2},
    "لبن": {"calories": 61, "protein": 3.2, "carbs": 4.8, "fat": 3.3},
    "جبنة": {"calories": 402, "protein": 25, "carbs": 1.3, "fat": 33},
    "بطاطس": {"calories": 77, "protein": 2, "carbs": 17, "fat": 0.1},
    "تونة": {"calories": 116, "protein": 26, "carbs": 0, "fat": 1},
}


# -------------------- البيانات --------------------

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# -------------------- الصفحة الرئيسية --------------------

@app.route("/", methods=["GET", "POST"])
def index():
    today = str(date.today())
    data = load_data()
    
    if request.method == "POST":
        food_name = request.form["food"]
        grams = float(request.form["grams"])

        if food_name not in FOOD_DB:
            return "الأكل مش موجود"

        if today not in data:
            data[today] = []

        ratio = grams / 100
        food_info = FOOD_DB[food_name]

        entry = {
            "name": food_name,
            "grams": grams,
            "calories": round(food_info["calories"] * ratio, 1),
            "protein": round(food_info["protein"] * ratio, 1),
            "carbs": round(food_info["carbs"] * ratio, 1),
            "fat": round(food_info["fat"] * ratio, 1),
        }

        data[today].append(entry)
        save_data(data)

        return redirect("/")

    # عرض البيانات
    foods = data.get(today, [])

    total = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}

    for item in foods:
        for key in total:
            total[key] += item[key]

    remaining = CALORIE_GOAL - total["calories"]

    return render_template(
        "index.html",
        foods=foods,
        total=total,
        goal=CALORIE_GOAL,
        remaining=remaining,
        today=today
    )


# -------------------- تشغيل السيرفر --------------------

if __name__ == "__main__":
    print("STARTING SERVER...")
    app.run(debug=True, use_reloader=False)