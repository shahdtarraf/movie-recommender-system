# movie-recommender-system-tmdb-dataset
A content based movie recommender system using cosine similarity

## 🚀 كيفية تشغيل البرنامج

### الخطوة 1: بناء النموذج
قبل تشغيل التطبيق، يجب بناء ملفات النموذج من البيانات:

```bash
python build_model.py
```

هذا الأمر سينشئ ملفات pickle:
- `model/movie_list.pkl` - قائمة الأفلام
- `model/similarity.pkl` - مصفوفة التشابه بين الأفلام

### الخطوة 2: تشغيل التطبيق
بعد بناء النموذج، شغل التطبيق باستخدام Streamlit:

```bash
streamlit run app.py
```

التطبيق سيكون متاحاً على:
- **Local URL:** http://localhost:8501 (أو رقم منفذ آخر إذا كان مشغول)
- **Network URL:** يمكن الوصول عليه من أجهزة أخرى على الشبكة

## ✅ ملاحظات مهمة

1. **يجب تشغيل `build_model.py` مرة واحدة أولاً** - لإنشاء ملفات النموذج المطلوبة
2. **استخدم `streamlit run` وليس `python app.py`** - لتشغيل التطبيق بشكل صحيح
3. **تأكد من وجود ملفات البيانات:**
   - `tmdb_5000_movies.csv`
   - `tmdb_5000_credits.csv`

