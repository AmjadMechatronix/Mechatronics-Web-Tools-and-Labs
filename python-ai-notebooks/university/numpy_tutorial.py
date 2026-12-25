"""
╔══════════════════════════════════════════════════════════════════════════════╗
║           دليل NumPy الشامل — من الصفر إلى الاحتراف                        ║
║           NumPy Complete Guide — From Zero to Pro                           ║
╚══════════════════════════════════════════════════════════════════════════════╝

المحتويات:
    1.  مقدمة وأساسيات الـ Array
    2.  أنواع البيانات (dtypes)
    3.  إنشاء مصفوفات جاهزة
    4.  الأبعاد والشكل (Shape & Dimensions)
    5.  الوصول للعناصر (Indexing & Slicing)
    6.  تعديل الشكل (Reshape & Flatten)
    7.  العمليات الحسابية
    8.  Broadcasting
    9.  الدوال الإحصائية
    10. الفرز والبحث
    11. العمليات على المحاور (Axis)
    12. المصفوفات العشوائية
    13. الجبر الخطي (Linear Algebra)
    14. حفظ وتحميل المصفوفات
    15. أمثلة عملية متقدمة

كيفية الاستخدام:
    - اضغط "Run Cell" فوق أي # %% لتشغيل ذلك الجزء فقط
    - النتيجة ستظهر تحته مباشرة في Python Interactive
"""

# %% [setup] — الاستيراد (شغّل هذا أولاً دائماً)
import numpy as np
print("✅ NumPy Version:", np.__version__, "— جاهز للعمل!")


# %% [1] — أساسيات Array
print("━" * 10)
print("  الجزء 1: أساسيات Array")
print("━" * 10)
    
arr = np.array([10, 20, 30, 40, 50])
print("\n[1] Array بسيطة:")
print("   arr =", arr)
print("   type =", type(arr))

my_list  = [1, 2, 3]
my_array = np.array([1, 2, 3])
print("\n[2] الفرق بين List و Array:")
print("   my_list  * 2 =", my_list  * 2)   # يكرر!
print("   my_array * 2 =", my_array * 2)   # يضرب كل عنصر

arr2d = np.array([[1, 2, 3], [4, 5, 6]])
print("\n[3] خصائص الـ Array:")
print("   arr2d =\n  ", arr2d)
print("   .shape  =", arr2d.shape)
print("   .ndim   =", arr2d.ndim)
print("   .size   =", arr2d.size)
print("   .dtype  =", arr2d.dtype)


# %% [2] — أنواع البيانات (dtypes)
print("━" * 60)
print("  الجزء 2: أنواع البيانات (dtypes)")
print("━" * 60)

a_int   = np.array([1, 2, 3], dtype=np.int32)
a_float = np.array([1, 2, 3], dtype=np.float64)
a_bool  = np.array([True, False, True], dtype=bool)

print("\n[4] أنواع البيانات:")
print("   int32  :", a_int,   "| dtype:", a_int.dtype)
print("   float64:", a_float, "| dtype:", a_float.dtype)
print("   bool   :", a_bool,  "| dtype:", a_bool.dtype)

arr_converted = a_int.astype(np.float64)
print("\n[5] تحويل النوع (astype):")
print("   من int32 إلى float64:", arr_converted)


# %% [3] — إنشاء مصفوفات جاهزة
print("━" * 60)
print("  الجزء 3: إنشاء مصفوفات جاهزة")
print("━" * 60)

print("\n[6]  np.zeros((3,4)):\n", np.zeros((3, 4)))
print("\n[7]  np.ones((2,3)):\n",  np.ones((2, 3)))
print("\n[8]  np.full((3,3), 7):\n", np.full((3, 3), 7))
print("\n[9]  np.eye(4):\n", np.eye(4))
print("\n[10] np.arange(0, 20, 2):", np.arange(0, 20, 2))
print("[11] np.linspace(0, 1, 6):", np.linspace(0, 1, 6))
print("[12] np.logspace(0, 3, 4):", np.logspace(0, 3, 4))


# %% [4] — الأبعاد والشكل (Shape & Dimensions)
print("━" * 60)
print("  الجزء 4: الأبعاد والشكل (Shape & Dimensions)")
print("━" * 60)

vec    = np.array([1, 2, 3, 4, 5])
mat    = np.array([[1, 2, 3], [4, 5, 6]])
tensor = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

print("\n[13] 1D Vector:", vec, "| shape:", vec.shape)
print("\n[14] 2D Matrix:\n", mat, "\n      shape:", mat.shape)
print("\n[15] 3D Tensor:\n", tensor, "\n      shape:", tensor.shape)


# %% [5] — الوصول للعناصر (Indexing & Slicing)
print("━" * 60)
print("  الجزء 5: الوصول للعناصر (Indexing & Slicing)")
print("━" * 60)

arr = np.array([10, 20, 30, 40, 50, 60, 70])
print("\n[16] Array:", arr)
print("   arr[0]    =", arr[0])
print("   arr[-1]   =", arr[-1])
print("   arr[2:5]  =", arr[2:5])
print("   arr[:3]   =", arr[:3])
print("   arr[::2]  =", arr[::2])

mat = np.array([[1, 2, 3, 4],
                [5, 6, 7, 8],
                [9, 10, 11, 12]])
print("\n[17] Matrix 2D:\n", mat)
print("   mat[0, 0]      =", mat[0, 0])
print("   mat[1, 2]      =", mat[1, 2])
print("   mat[0, :]      =", mat[0, :])
print("   mat[:, 1]      =", mat[:, 1])
print("   mat[0:2, 1:3] =\n", mat[0:2, 1:3])

arr = np.array([5, 12, 3, 19, 7, 25, 1])
print("\n[18] Boolean Indexing:")
print("   arr =", arr)
print("   arr[arr > 10] =", arr[arr > 10])


# %% [6] — تعديل الشكل (Reshape & Flatten)
print("━" * 60)
print("  الجزء 6: تعديل الشكل (Reshape & Flatten)")
print("━" * 60)

arr = np.arange(1, 13)
print("\n[19] Array الأصلية:", arr)
print("\n[20] reshape(3, 4):\n", arr.reshape(3, 4))
print("\n[21] reshape(4, -1):\n", arr.reshape(4, -1))

mat3x4 = arr.reshape(3, 4)
print("\n[22] flatten():", mat3x4.flatten())
print("\n[23] transpose:\n", mat3x4.T)


# %% [7] — العمليات الحسابية
print("━" * 60)
print("  الجزء 7: العمليات الحسابية")
print("━" * 60)

a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])
print("\n[24] a =", a, "| b =", b)
print("   a + b  =", a + b)
print("   b - a  =", b - a)
print("   a * b  =", a * b)
print("   b / a  =", b / a)
print("   a ** 3 =", a ** 3)

print("\n[25] دوال رياضية:")
print("   sqrt([1,4,9,16]) =", np.sqrt([1, 4, 9, 16]))
print("   exp([0,1,2])     =", np.round(np.exp([0, 1, 2]), 3))
print("   log([1,e,e^2])   =", np.round(np.log([1, np.e, np.e**2]), 3))
print("   abs([-3,-1, 2])  =", np.abs([-3, -1, 2]))

m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])
print("\n[26] ضرب المصفوفات (m1 @ m2):\n", m1 @ m2)


# %% [8] — Broadcasting
print("━" * 60)
print("  الجزء 8: Broadcasting")
print("━" * 60)

arr = np.array([1, 2, 3, 4, 5])
print("\n[27] arr + 100 =", arr + 100)

mat = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
row = np.array([10, 20, 30])
col = np.array([[100], [200], [300]])
print("\n[28] mat + row (Broadcasting):\n", mat + row)
print("\n[29] mat + col (Broadcasting):\n", mat + col)


# %% [9] — الدوال الإحصائية
print("━" * 60)
print("  الجزء 9: الدوال الإحصائية")
print("━" * 60)

data = np.array([14, 7, 22, 3, 18, 9, 25, 11, 16, 5])
print("\n[30] data =", data)
print("   sum    =", np.sum(data))
print("   mean   =", np.mean(data))
print("   median =", np.median(data))
print("   std    =", np.round(np.std(data), 2))
print("   var    =", np.round(np.var(data), 2))
print("   min    =", np.min(data), "| argmin =", np.argmin(data))
print("   max    =", np.max(data), "| argmax =", np.argmax(data))
print("   p25    =", np.percentile(data, 25))
print("   p75    =", np.percentile(data, 75))


# %% [10] — الفرز والبحث
print("━" * 60)
print("  الجزء 10: الفرز والبحث")
print("━" * 60)

arr = np.array([5, 2, 8, 1, 9, 3, 7])
print("\n[31] arr =", arr)
print("   sort (تصاعدي) =", np.sort(arr))
print("   sort (تنازلي) =", np.sort(arr)[::-1])
print("   argsort       =", np.argsort(arr))

arr2 = np.array([3, 1, 4, 1, 5, 9, 2, 6, 5, 3])
unique, counts = np.unique(arr2, return_counts=True)
print("\n[32] unique:", unique, "| counts:", counts)

arr3 = np.array([10, 25, 5, 40, 15, 30])
print("\n[33] np.where(arr > 20):", np.where(arr3 > 20)[0])
print("   np.where استبدال:", np.where(arr3 > 20, 999, arr3))


# %% [11] — العمليات على المحاور (Axis)
print("━" * 60)
print("  الجزء 11: العمليات على المحاور (Axis)")
print("━" * 60)

mat = np.array([[3, 1, 4], [1, 5, 9], [2, 6, 5]])
print("\n[34] mat:\n", mat)
print("   sum(axis=0) عمودياً:", np.sum(mat, axis=0))
print("   sum(axis=1) أفقياً :", np.sum(mat, axis=1))
print("   max(axis=0)        :", np.max(mat, axis=0))
print("   max(axis=1)        :", np.max(mat, axis=1))
print("   cumsum(axis=1):\n", np.cumsum(mat, axis=1))


# %% [12] — المصفوفات العشوائية (Random)
print("━" * 60)
print("  الجزء 12: المصفوفات العشوائية (Random)")
print("━" * 60)

np.random.seed(42)
print("\n[35] rand    (0-1)     :", np.round(np.random.rand(5), 3))
print("[36] randint (0-100)   :", np.random.randint(0, 100, 5))
print("[37] randn   (normal)  :", np.round(np.random.randn(5), 3))
print("[38] normal  (mu=5,s=2):", np.round(np.random.normal(5, 2, 5), 3))
print("[39] uniform (0-10)    :", np.round(np.random.uniform(0, 10, 5), 3))

arr = np.array([10, 20, 30, 40, 50])
np.random.shuffle(arr)
print("[40] shuffle:", arr)
print("[41] choice :", np.random.choice(arr, 3))


# %% [13] — الجبر الخطي (Linear Algebra)
print("━" * 60)
print("  الجزء 13: الجبر الخطي (Linear Algebra)")
print("━" * 60)

A = np.array([[2, 1], [5, 3]])
print("\n[42] A =\n", A)
print("\n[43] det(A) =", np.linalg.det(A))
print("\n[44] inv(A) =\n", np.linalg.inv(A))
print("\n[45] A @ inv(A) =\n", np.round(A @ np.linalg.inv(A), 0))

b = np.array([5, 13])
x = np.linalg.solve(A, b)
print("\n[46] حل المعادلات: 2x+y=5, 5x+3y=13")
print("   x =", x[0], "| y =", x[1])

v = np.array([3, 4])
print("\n[47] norm([3,4]) =", np.linalg.norm(v))

eigenvalues, _ = np.linalg.eig(A)
print("[48] eigenvalues =", np.round(eigenvalues, 3))


# %% [14] — دمج وتقسيم المصفوفات
print("━" * 60)
print("  الجزء 14: دمج وتقسيم المصفوفات")
print("━" * 60)

a = np.array([[1, 2, 3], [4, 5, 6]])
b = np.array([[7, 8, 9], [10, 11, 12]])
print("\n[49] vstack:\n",  np.vstack([a, b]))
print("\n[50] hstack:\n",  np.hstack([a, b]))

arr = np.arange(1, 13)
print("\n[51] split(arr, 3):", np.split(arr, 3))
print("[52] array_split(arr, 5):", np.array_split(arr, 5))


# %% [15] — حفظ وتحميل المصفوفات (Save & Load)
print("━" * 60)
print("  الجزء 15: حفظ وتحميل المصفوفات (Save & Load)")
print("━" * 60)

arr_to_save = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
np.save("my_array.npy", arr_to_save)
loaded = np.load("my_array.npy")
print("\n[53] حفظ/تحميل .npy:\n", loaded)

np.savetxt("my_array.csv", arr_to_save, delimiter=",", fmt="%d")
loaded_csv = np.loadtxt("my_array.csv", delimiter=",")
print("\n[54] حفظ/تحميل .csv:\n", loaded_csv)

np.savez("multi.npz", x=np.array([1,2,3]), y=np.array([4,5,6]))
data = np.load("multi.npz")
print("\n[55] حفظ/تحميل .npz: x=%s, y=%s" % (data['x'], data['y']))


# %% [16] — أمثلة عملية متقدمة
print("━" * 60)
print("  الجزء 16: أمثلة عملية متقدمة")
print("━" * 60)

# مثال 1: تحليل درجات
print("\n[56] تحليل درجات الطلاب:")
students = np.array([[85, 90, 78, 92],
                     [70, 65, 80, 75],
                     [95, 88, 91, 97],
                     [60, 72, 68, 55]])
for i, row in enumerate(students):
    avg = np.mean(row)
    grade = "ممتاز" if avg >= 90 else "جيد جداً" if avg >= 80 else "جيد" if avg >= 70 else "مقبول"
    print(f"   طالب {i+1}: {row} | المعدل: {avg:.1f} | {grade}")

# مثال 2: Normalization
print("\n[57] Normalization:")
data = np.array([200, 400, 600, 800, 1000])
norm = (data - data.min()) / (data.max() - data.min())
print("   أصلية  :", data)
print("   مطبعة  :", np.round(norm, 2))

# مثال 3: Moving Average
print("\n[58] Moving Average:")
prices = np.array([100, 105, 102, 108, 115, 112, 120, 118, 125, 130])
ma = np.convolve(prices, np.ones(3)/3, mode='valid')
print("   الأسعار    :", prices)
print("   متوسط متحرك:", np.round(ma, 2))

print("\n" + "=" * 60)
print("  🎉 تهانيك! أنت الآن تعرف NumPy من الصفر إلى الاحتراف")
print("=" * 60)
