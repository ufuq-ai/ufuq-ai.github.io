"""«نجمتك تعيش»: يبني صفحة star/index.html من مصادر هذا المجلد.  python3 build.py <مجلد أفق> <مجلد الناتج> [try]
try للمعاينة فقط: يسمح بالقفز في الزمن من خارج الصفحة. نسخة الموقع بدونه."""
import importlib.util,json,os,re,sys
H=os.path.dirname(os.path.abspath(__file__));R=lambda n:open(os.path.join(H,n),encoding='utf-8').read()
def build(root,out,tr=False,extra=''):
    sys.path.insert(0,os.path.join(root,'tools'))
    sp=importlib.util.spec_from_file_location('me_b',os.path.join(root,'tools','me','build.py'));me=importlib.util.module_from_spec(sp);sp.loader.exec_module(me)
    head=('<meta name="description" content="اختر نجمة تولد الآن في أفق، وتعيش وتكبر وأنت غائب. كل يوم عندك 100 مليون سنة من عمرها.">\n<link rel="canonical" href="https://ufuq-ai.github.io/star/">\n'
      '<meta property="og:title" content="نجمتك تعيش"><meta property="og:description" content="اختر نجمة تولد الآن، وتعيش وتكبر وأنت غائب. كل يوم عندك 100 مليون سنة من عمرها."><meta property="og:image" content="https://ufuq-ai.github.io/star/og.jpg"><meta property="og:url" content="https://ufuq-ai.github.io/star/"><meta property="og:type" content="website"><meta property="og:locale" content="ar_SA"><meta name="twitter:card" content="summary_large_image">\n'
      '<link rel="icon" href="../favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../apple-touch-icon.png"><link rel="manifest" href="../manifest.webmanifest">\n'
      '<script>try{if((JSON.parse(localStorage.getItem("ufuq-set")||"{}")||{}).red)document.documentElement.className="red-mode"}catch(e){}</script>\n'+me.fonts_css())
    app=R('app.js').replace('/*TRY*/false','true' if tr else 'false').replace('/*IMG*/{}',R('thumbs.json'))
    if not tr:
        app,n=re.subn(r'/\* للمعاينة: [^\n]*\nif\(TRY\)[^\n]*\n','',app);assert n==1,'star/build: سطر المعاينة'
        for a,b in (('let OFF=TRY?+store.get("ufuq-life-off")||0:0;','const OFF=0;'),('const TRY=false, IMG=','const IMG=')):
            assert app.count(a)==1,a;app=app.replace(a,b)
    ground=R('parts/ground-core.js').replace(' //@@PROPS@@\n',R('parts/ground-props.js'))  # المحرك، وفي وسطه الرسومات
    pg=R('page.html')
    for a,b in (('<!--HEAD-->',head),('/*FRAG*/',R('scene.frag')),('/*DATA*/',R('data.js')),('/*GROUND*/',ground),('/*APP*/',app)):
        assert pg.count(a)==1,a;pg=pg.replace(a,b)
    if not tr:pg=pg.replace('<meta name="robots" content="noindex">\n','')
    pg=pg.replace('</head>',extra+'</head>',1);os.makedirs(out,exist_ok=True);open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(pg);return len(pg)
if __name__=='__main__':print(build(sys.argv[1],sys.argv[2],len(sys.argv)>3))
