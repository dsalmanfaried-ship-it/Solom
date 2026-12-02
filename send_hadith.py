import json,os,sys,time,urllib.error,urllib.parse,urllib.request
tok,chat=os.environ.get('TG_TOKEN','').strip(),os.environ.get('TG_CHAT','').strip()
if not tok or not chat:sys.exit('TG_TOKEN و TG_CHAT لازم يتحطوا في Settings > Secrets')
every=max(1,int(os.environ.get('EVERY_DAYS') or 2))
days=int((time.time()+7200)//86400)  # يوم بتوقيت القاهرة
if not os.environ.get('FORCE') and days%every:
    print('مش يوم الإرسال');sys.exit(0)
items=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','hadith.json'),encoding='utf-8'))
h=items[(days//every)%len(items)]
text=('📖 من القرآن الكريم' if h['s'].startswith('سورة') else '🌿 من الصحة النبوية')+'\n\n'+h['t']+'\n\n📚 '+h['s']+('\n⚠️ '+h['n'] if h.get('n') else '')
api=os.environ.get('TG_API','https://api.telegram.org')
data=urllib.parse.urlencode({'chat_id':chat,'text':text}).encode()
for i in range(4):
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(f'{api}/bot{tok}/sendMessage',data=data),timeout=30))
        print('تم');sys.exit(0)
    except urllib.error.HTTPError as e:
        try:d=json.load(e).get('description','')
        except Exception:d=''
        if e.code==401:sys.exit('التوكن غلط (401)')
        if e.code in(400,403):sys.exit(f'Chat ID غلط أو البوت متحجوب، لازم تبعت للبوت Start الأول ({e.code}): {d}')
        print(f'محاولة {i+1}: HTTP {e.code} {d}')
    except Exception as e:
        print(f'محاولة {i+1}: {type(e).__name__}')
    time.sleep(5*(i+1))
sys.exit('فشل الإرسال بعد عدة محاولات')
