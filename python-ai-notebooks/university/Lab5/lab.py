from pandas._libs import properties
from pandas import errors
import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt 
from datetime import datetime 

df=pd.read_excel("ecommerce_orders.xlsx")

pd.set_option('display.max_rows', None)   # لعرض جميع الصفوف دون اختصارها بنقاط
pd.set_option('display.max_columns', None) # لعرض جميع الأعمدة دون اختصارها
pd.set_option('display.width', None)       # لضبط عرض النص تلقائياً ليعرض الجدول بالكامل في سطر واحد دون التفاف السطور

#print(df) # طباعة الجدول بالكامل
#print(df.shape[1]) # طباعة عدد الأعمدة فقط (البعد الثاني للمصفوفة)
#print(df.info()) # يعطي ملخصاً عن الجدول: أسماء الأعمدة، عدد القيم غير الفارغة (Non-Null)، ونوع البيانات لكل عمود
#print(df.describe(include='all').T) # يعطي إحصاءات وصفية (المتوسط الحسابي، القيم العظمى والصغرى، إلخ)، والرمز .T يقوم بتدوير الجدول (يجعل الصفوف أعمدة) لتسهيل القراءة
#print(df.nunique()) # لحساب عدد القيم الفريدة (غير المتكررة) في كل عمود (مثال: كم منتج فريد أو كم حالة طلب لدينا)


df.columns=df.columns.str.strip().str.lower()
print(df['product'])
#print(df['category'])
text_cols=["customer_name","order_id","product","category","payment_method","status"]


#i هو العداد 
for i in text_cols:
    df[i]=df[i].astype(str).str.strip()
    df[i]=df[i].replace("nan", np.nan)
    df[i]=df[i].str.title()
    print(df)
    df["order_date"]= pd.to_datetime(df["order_date"],errors='coerce')
    print(df["order_date"])

df["quantity"]=pd.to_numeric(df["quantity"],errors='coerce').astype("Int64")
print(df["quantity"]) 

df["price"]=pd.to_numeric(df["price"],errors='coerce')
print(df["price"])



    






    







