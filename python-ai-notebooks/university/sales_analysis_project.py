"""
╔══════════════════════════════════════════════════════════════════════════════╗
║       مشروع: نظام تحليل مبيعات متجر إلكتروني                              ║
║       Project: E-Commerce Sales Analysis System                             ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  البيانات: 500 طلب شراء لمدة سنة كاملة (2024)                              ║
║  المكتبات: NumPy فقط                                                        ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import sys
import numpy as np

# إصلاح encoding للـ Windows (لدعم العربية والإيموجي)
sys.stdout.reconfigure(encoding='utf-8')

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# ⚙️  توليد البيانات الافتراضية الواقعية
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
np.random.seed(2024)

NUM_ORDERS = 500   # عدد الطلبات

# الفئات والمنتجات
CATEGORIES   = ["إلكترونيات", "ملابس", "كتب", "منزل وحديقة", "رياضة"]
CITIES       = ["الرياض", "جدة", "الدمام", "مكة", "المدينة"]
PAYMENT_METHODS = ["بطاقة ائتمان", "Apple Pay", "تحويل بنكي", "الدفع عند الاستلام"]

# توليد بيانات الطلبات
order_ids     = np.arange(1001, 1001 + NUM_ORDERS)                         # أرقام الطلبات
months        = np.random.randint(1, 13, NUM_ORDERS)                        # الشهر (1-12)
days          = np.random.randint(1, 29, NUM_ORDERS)                        # اليوم
category_ids  = np.random.choice([0, 1, 2, 3, 4], NUM_ORDERS,
                                  p=[0.30, 0.25, 0.15, 0.20, 0.10])        # معظمها إلكترونيات
city_ids      = np.random.choice([0, 1, 2, 3, 4], NUM_ORDERS,
                                  p=[0.35, 0.25, 0.20, 0.12, 0.08])        # الرياض الأكثر
payment_ids   = np.random.choice([0, 1, 2, 3], NUM_ORDERS,
                                  p=[0.40, 0.30, 0.20, 0.10])

# الكميات والأسعار حسب الفئة
base_prices = np.array([450.0, 120.0, 45.0, 200.0, 350.0])
unit_prices = base_prices[category_ids] * (0.7 + np.random.rand(NUM_ORDERS) * 0.6)
quantities  = np.random.randint(1, 6, NUM_ORDERS)
revenues    = unit_prices * quantities

# الخصومات والضريبة
discount_pct = np.where(revenues > 1000, 0.10, np.where(revenues > 500, 0.05, 0.0))
discounts    = revenues * discount_pct
net_revenue  = revenues - discounts
vat          = net_revenue * 0.15   # ضريبة القيمة المضافة 15%
total        = net_revenue + vat

# حالة الطلب
status_ids   = np.random.choice([0, 1, 2, 3], NUM_ORDERS, p=[0.75, 0.10, 0.08, 0.07])
STATUS_LABELS = ["مكتمل", "قيد المعالجة", "مُرجَع", "ملغي"]

print("=" * 70)
print("   📦 نظام تحليل مبيعات متجر إلكتروني — 2024")
print("=" * 70)
print(f"\n   إجمالي الطلبات: {NUM_ORDERS} طلب")
print(f"   الفترة: يناير 2024 — ديسمبر 2024\n")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📊 القسم 1: ملخص المبيعات العام
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
print("━" * 70)
print("  📊 القسم 1: ملخص المبيعات العام")
print("━" * 70)

completed_mask = (status_ids == 0)  # الطلبات المكتملة فقط
completed_total = total[completed_mask]

print(f"\n  ┌─ إجمالي الإيرادات الكاملة   : {total.sum():>12,.2f} ريال")
print(f"  ├─ إيرادات الطلبات المكتملة  : {completed_total.sum():>12,.2f} ريال")
print(f"  ├─ متوسط قيمة الطلب          : {total.mean():>12,.2f} ريال")
print(f"  ├─ أعلى طلب قيمةً            : {total.max():>12,.2f} ريال")
print(f"  ├─ أدنى طلب قيمةً            : {total.min():>12,.2f} ريال")
print(f"  ├─ إجمالي الخصومات الممنوحة  : {discounts.sum():>12,.2f} ريال")
print(f"  ├─ إجمالي ضريبة القيمة المضافة: {vat.sum():>12,.2f} ريال")
print(f"  └─ إجمالي الكميات المباعة    : {quantities.sum():>12,} وحدة")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📅 القسم 2: تحليل الإيرادات الشهرية
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
print("\n" + "━" * 70)
print("  📅 القسم 2: تحليل الإيرادات الشهرية")
print("━" * 70)

MONTH_NAMES = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
               "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]

monthly_revenue = np.array([total[months == m].sum() for m in range(1, 13)])
monthly_orders  = np.array([np.sum(months == m) for m in range(1, 13)])
monthly_avg     = np.array([total[months == m].mean() if np.sum(months == m) > 0 else 0
                             for m in range(1, 13)])

print(f"\n  {'الشهر':<12} {'الإيرادات (ريال)':<22} {'عدد الطلبات':<15} {'متوسط الطلب'}")
print("  " + "─" * 65)
for i in range(12):
    bar = "█" * int(monthly_revenue[i] / monthly_revenue.max() * 20)
    print(f"  {MONTH_NAMES[i]:<12} {monthly_revenue[i]:>18,.2f}   {monthly_orders[i]:>8}       {monthly_avg[i]:>10,.2f}")

best_month  = np.argmax(monthly_revenue)
worst_month = np.argmin(monthly_revenue)
print(f"\n  🏆 أفضل شهر : {MONTH_NAMES[best_month]} ({monthly_revenue[best_month]:,.2f} ريال)")
print(f"  📉 أضعف شهر : {MONTH_NAMES[worst_month]} ({monthly_revenue[worst_month]:,.2f} ريال)")

# النمو الشهري
monthly_growth = np.diff(monthly_revenue) / monthly_revenue[:-1] * 100
best_growth_idx  = np.argmax(monthly_growth)
worst_growth_idx = np.argmin(monthly_growth)
print(f"\n  📈 أعلى نمو  : {MONTH_NAMES[best_growth_idx]} → {MONTH_NAMES[best_growth_idx+1]}"
      f"  ({monthly_growth[best_growth_idx]:+.1f}%)")
print(f"  📉 أكبر تراجع: {MONTH_NAMES[worst_growth_idx]} → {MONTH_NAMES[worst_growth_idx+1]}"
      f"  ({monthly_growth[worst_growth_idx]:+.1f}%)")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 🗂️ القسم 3: تحليل المبيعات حسب الفئة
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
print("\n" + "━" * 70)
print("  🗂️  القسم 3: تحليل المبيعات حسب الفئة")
print("━" * 70)

cat_revenue  = np.array([total[category_ids == c].sum() for c in range(5)])
cat_orders   = np.array([np.sum(category_ids == c) for c in range(5)])
cat_avg      = cat_revenue / cat_orders
cat_share    = cat_revenue / cat_revenue.sum() * 100

cat_sorted_idx = np.argsort(cat_revenue)[::-1]

print(f"\n  {'الفئة':<20} {'الإيرادات':<20} {'الطلبات':<12} {'المتوسط':<15} {'الحصة%'}")
print("  " + "─" * 70)
for i in cat_sorted_idx:
    bar = "█" * int(cat_share[i] / 2)
    print(f"  {CATEGORIES[i]:<20} {cat_revenue[i]:>15,.2f}   {cat_orders[i]:>8}   "
          f"{cat_avg[i]:>10,.2f}   {cat_share[i]:>6.1f}%  {bar}")

print(f"\n  🥇 أعلى فئة مبيعاً : {CATEGORIES[np.argmax(cat_revenue)]}")
print(f"  🔢 أكثر فئة طلباً  : {CATEGORIES[np.argmax(cat_orders)]}")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 🏙️ القسم 4: تحليل المبيعات حسب المدينة
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
print("\n" + "━" * 70)
print("  🏙️  القسم 4: تحليل المبيعات حسب المدينة")
print("━" * 70)

city_revenue = np.array([total[city_ids == c].sum() for c in range(5)])
city_orders  = np.array([np.sum(city_ids == c) for c in range(5)])
city_share   = city_revenue / city_revenue.sum() * 100

city_sorted_idx = np.argsort(city_revenue)[::-1]

print(f"\n  {'المدينة':<15} {'الإيرادات':<20} {'الطلبات':<12} {'الحصة%':<10} {'المؤشر'}")
print("  " + "─" * 65)
for i in city_sorted_idx:
    bar = "▓" * int(city_share[i] / 2)
    print(f"  {CITIES[i]:<15} {city_revenue[i]:>15,.2f}   {city_orders[i]:>8}   "
          f"{city_share[i]:>7.1f}%  {bar}")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 💳 القسم 5: تحليل طرق الدفع
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
print("\n" + "━" * 70)
print("  💳 القسم 5: تحليل طرق الدفع")
print("━" * 70)

pay_revenue = np.array([total[payment_ids == p].sum() for p in range(4)])
pay_orders  = np.array([np.sum(payment_ids == p) for p in range(4)])
pay_share   = pay_orders / pay_orders.sum() * 100

print(f"\n  {'طريقة الدفع':<22} {'الإيرادات':<20} {'الطلبات':<12} {'النسبة%'}")
print("  " + "─" * 62)
for i in np.argsort(pay_revenue)[::-1]:
    print(f"  {PAYMENT_METHODS[i]:<22} {pay_revenue[i]:>15,.2f}   "
          f"{pay_orders[i]:>8}   {pay_share[i]:>7.1f}%")

print(f"\n  💡 الأكثر استخداماً: {PAYMENT_METHODS[np.argmax(pay_orders)]}"
      f" ({pay_share[np.argmax(pay_orders)]:.1f}%)")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📦 القسم 6: تحليل حالات الطلبات
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
print("\n" + "━" * 70)
print("  📦 القسم 6: تحليل حالات الطلبات")
print("━" * 70)

status_counts  = np.array([np.sum(status_ids == s) for s in range(4)])
status_revenue = np.array([total[status_ids == s].sum() for s in range(4)])

ICONS = ["✅", "⏳", "🔄", "❌"]
print()
for i in range(4):
    pct = status_counts[i] / NUM_ORDERS * 100
    print(f"  {ICONS[i]} {STATUS_LABELS[i]:<18}: {status_counts[i]:>4} طلب "
          f"({pct:5.1f}%)  |  {status_revenue[i]:>12,.2f} ريال")

return_rate  = status_counts[2] / NUM_ORDERS * 100
cancel_rate  = status_counts[3] / NUM_ORDERS * 100
complete_rate = status_counts[0] / NUM_ORDERS * 100
print(f"\n  📊 معدل الإتمام   : {complete_rate:.1f}%")
print(f"  📊 معدل الإرجاع   : {return_rate:.1f}%")
print(f"  📊 معدل الإلغاء   : {cancel_rate:.1f}%")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📈 القسم 7: التحليل الإحصائي المتقدم
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
print("\n" + "━" * 70)
print("  📈 القسم 7: التحليل الإحصائي المتقدم")
print("━" * 70)

# توزيع قيم الطلبات
q1  = np.percentile(total, 25)
q2  = np.percentile(total, 50)
q3  = np.percentile(total, 75)
iqr = q3 - q1

print(f"\n  توزيع قيم الطلبات:")
print(f"  ├─ الربع الأول  (Q1): {q1:>10,.2f} ريال")
print(f"  ├─ الوسيط       (Q2): {q2:>10,.2f} ريال")
print(f"  ├─ الربع الثالث (Q3): {q3:>10,.2f} ريال")
print(f"  └─ المدى الربيعي(IQR):{iqr:>10,.2f} ريال")

# اكتشاف الطلبات غير الاعتيادية (Outliers)
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr
outliers    = total[(total < lower_bound) | (total > upper_bound)]
print(f"\n  🔍 الطلبات غير الاعتيادية (Outliers):")
print(f"  ├─ الحد الأدنى: {lower_bound:,.2f} ريال")
print(f"  ├─ الحد الأعلى: {upper_bound:,.2f} ريال")
print(f"  └─ عدد الطلبات غير الاعتيادية: {len(outliers)}")

# الفصول
q1_mask = (months >= 1)  & (months <= 3)
q2_mask = (months >= 4)  & (months <= 6)
q3_mask = (months >= 7)  & (months <= 9)
q4_mask = (months >= 10) & (months <= 12)

print(f"\n  المبيعات الفصلية:")
print(f"  ├─ Q1 (يناير-مارس)    : {total[q1_mask].sum():>12,.2f} ريال  ({q1_mask.sum()} طلب)")
print(f"  ├─ Q2 (أبريل-يونيو)  : {total[q2_mask].sum():>12,.2f} ريال  ({q2_mask.sum()} طلب)")
print(f"  ├─ Q3 (يوليو-سبتمبر) : {total[q3_mask].sum():>12,.2f} ريال  ({q3_mask.sum()} طلب)")
print(f"  └─ Q4 (أكتوبر-ديسمبر): {total[q4_mask].sum():>12,.2f} ريال  ({q4_mask.sum()} طلب)")

# الارتباط بين الكمية والإيراد
corr = np.corrcoef(quantities, total)[0, 1]
print(f"\n  📐 معامل الارتباط (الكمية ↔ الإيراد): {corr:.4f}")

# المتوسط المتحرك الشهري (Trend)
moving_avg_3 = np.convolve(monthly_revenue, np.ones(3)/3, mode='valid')
print(f"\n  📉 المتوسط المتحرك لـ 3 أشهر (بالريال):")
for i, val in enumerate(moving_avg_3):
    period = f"{MONTH_NAMES[i]}→{MONTH_NAMES[i+2]}"
    print(f"     {period:<25}: {val:>12,.2f}")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 💎 القسم 8: الطلبات العليا (Top Orders)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
print("\n" + "━" * 70)
print("  💎 القسم 8: أعلى 10 طلبات قيمةً")
print("━" * 70)

top10_idx = np.argsort(total)[::-1][:10]
print(f"\n  {'الترتيب':<10} {'رقم الطلب':<12} {'الفئة':<18} {'المدينة':<12} {'القيمة'}")
print("  " + "─" * 65)
for rank, idx in enumerate(top10_idx, 1):
    print(f"  {rank:<10} #{order_ids[idx]:<10} {CATEGORIES[category_ids[idx]]:<18} "
          f"{CITIES[city_ids[idx]]:<12} {total[idx]:>10,.2f} ريال")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 💡 القسم 9: توصيات ذكية مبنية على البيانات
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
print("\n" + "━" * 70)
print("  💡 القسم 9: توصيات مبنية على البيانات")
print("━" * 70)

best_cat_idx    = np.argmax(cat_revenue)
worst_cat_idx   = np.argmin(cat_revenue)
best_city_idx   = np.argmax(city_revenue)
best_month_idx  = np.argmax(monthly_revenue)
best_payment    = PAYMENT_METHODS[np.argmax(pay_revenue)]

print(f"""
1. 📦 ركّز على فئة "{CATEGORIES[best_cat_idx]}" لأنها الأعلى إيراداً بنسبة {cat_share[best_cat_idx]:.1f}% من إجمالي المبيعات.

2. 🏙️  استثمر في مدينة "{CITIES[best_city_idx]}" لأنها تمثل أكبر سوق لديك بنسبة {city_revenue[best_city_idx]/city_revenue.sum()*100:.1f}%.

3. 📅 شهر "{MONTH_NAMES[best_month_idx]}" هو أفضل أشهرك، فعّل حملات تسويقية في هذا الوقت من السنة.

4. 💳 طريقة الدفع "{best_payment}" هي الأكثر استخداماً، تأكد من سلاسة تجربتها.

5. 🔄 معدل الإرجاع {return_rate:.1f}% يستوجب مراجعة سياسة ضمان منتجات "{CATEGORIES[best_cat_idx]}".

6. 📉 فئة "{CATEGORIES[worst_cat_idx]}" تحتاج إلى تحسين التسويق أو مراجعة الأسعار لزيادة مبيعاتها.
""")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 💾 القسم 10: حفظ التقرير
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
print("━" * 70)
print("  💾 القسم 10: حفظ بيانات التقرير")
print("━" * 70)

# حفظ ملخص شهري كـ CSV
report_matrix = np.column_stack([
    np.arange(1, 13),
    monthly_orders,
    monthly_revenue,
    monthly_avg
])
np.savetxt(
    "monthly_report_2024.csv",
    report_matrix,
    delimiter=",",
    header="month,orders,revenue,avg_order",
    fmt=["%.0f", "%.0f", "%.2f", "%.2f"],
    comments=""
)

# حفظ بيانات الفئات
category_matrix = np.column_stack([
    np.arange(5),
    cat_orders,
    cat_revenue,
    cat_avg,
    cat_share
])
np.savetxt(
    "category_report_2024.csv",
    category_matrix,
    delimiter=",",
    header="category_id,orders,revenue,avg_order,market_share_pct",
    fmt=["%.0f", "%.0f", "%.2f", "%.2f", "%.2f"],
    comments=""
)

# حفظ كل البيانات بصيغة .npz
np.savez_compressed(
    "sales_data_2024.npz",
    order_ids    = order_ids,
    months       = months,
    days         = days,
    category_ids = category_ids,
    city_ids     = city_ids,
    payment_ids  = payment_ids,
    quantities   = quantities,
    unit_prices  = unit_prices,
    revenues     = revenues,
    discounts    = discounts,
    net_revenue  = net_revenue,
    vat          = vat,
    total        = total,
    status_ids   = status_ids
)

print(f"""
  تم حفظ الملفات التالية:
  ├─ monthly_report_2024.csv  — تقرير شهري
  ├─ category_report_2024.csv — تقرير الفئات
  └─ sales_data_2024.npz      — كل بيانات المبيعات (مضغوطة)
""")

print("=" * 70)
print("  ✅ انتهى التقرير! تم تحليل 500 طلب بنجاح باستخدام NumPy فقط")
print("=" * 70)
