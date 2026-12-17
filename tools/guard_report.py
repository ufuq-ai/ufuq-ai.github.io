"""3.5 «الموقع يبلّغ عن سارقه»: كود صغير يُزرع في حارسي النسخة المنقولة (GUARD وGUARD2) في build_public.py وbuild_en.py.

يعمل بعد أن يتأكد الحارس أن الصفحة على نطاق غريب، والمتغير h فيه اسم النطاق بحروف صغيرة.
يرسل إلى عدّاد GoatCounter صورة واحدة (count?e=1) فيها اسم النطاق فقط، بلا Referer، مرة واحدة في كل فتح للصفحة.
"""


def report(prefix, title):
    """prefix: بداية مسار الحدث في لوحة العدّاد، وtitle: بداية عنوانه، ويُضاف بعدهما اسم النطاق."""
    return ('try{if(!window.__ufqR){window.__ufqR=1;var n=false;try{n=!!(JSON.parse(localStorage.getItem("ufuq-set")||"{}")||{}).nocount}catch(_){}'
     'if(!n){var d=h.replace(/[^a-z0-9.-]/g,"").slice(0,120),c=["tnuoc/moc.retnuoctaog.ia-qufu//:sptth"].map(function(s){return s.split("").reverse().join("")})[0],i=new Image();'
     'try{i.referrerPolicy="no-referrer"}catch(_){}'
     'i.src=c+"?e=1&p="+encodeURIComponent("'+prefix+'"+d)+"&t="+encodeURIComponent("'+title+'"+d)+(navigator.webdriver?"&b=153":"")+"&rnd="+Math.random().toString(36).slice(2);'
     'window.__ufqI=i}}}catch(_){}')
