# 1.16.1 فحص الروابط الأسبوعي (8 ديسمبر 2026، الدفعة 3 من 13): خالد «سو افضل خيار».
#  - K53 (مسبار الأمل): رابط وكالة أنباء الإمارات لا يظهر نصه لأدوات الفحص (الصفحة تُبنى بجافاسكربت)،
#    فاستُبدل بصفحة المكتب الإعلامي لحكومة دبي (مصدر حكومي رسمي) وفيها: أول مهمة عربية لاستكشاف كوكب آخر،
#    ودخول مدار المريخ في 9 فبراير 2021، ودراسة الغلاف الجوي في أوقات اليوم المختلفة وعبر الفصول.
import os
D=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(D,'..','src','ai-horizon.html')
s=open(P,encoding='utf-8').read()
def rep(o,n,count=1):
    global s
    assert s.count(o)==count,(s.count(o),o[:70])
    s=s.replace(o,n)
rep('"K53": ["https://www.wam.ae/en/article/hszrbqng-uaes-hope-probe-reaches-mars-orbit", "وكالة أنباء الإمارات"]',
    '"K53": ["https://mediaoffice.ae/en/news/2021/july/19-07/emirates-mars-mission-marks-busy-first-year", "المكتب الإعلامي لحكومة دبي"]')
rep('الإصدار 1.16 · آخر تحديث 8 ديسمبر 2026','الإصدار 1.16.1 · آخر تحديث 8 ديسمبر 2026')
rep('{v:"1.16",date:"2026-12-08",title:"رسالة وداع",items:[',
    '{v:"1.16",date:"2026-12-08",title:"رسالة وداع",fixes:[{v:"1.16.1",date:"2026-12-08",text:"تحديث روابط مصادر: مسبار الأمل الإماراتي."}],items:[')
open(P,'w',encoding='utf-8').write(s)
print('ok')
