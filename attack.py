import os, random, time, io, base64, glob, requests
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance

BASE = "http://54.95.215.23/api.php"
KEY = b"DCM4ERIaivoPsTYw"
NAMES = [x.strip() for x in open("names.txt", encoding="utf-8") if x.strip()]
FACES = glob.glob("faces/*.jpg")
MODELS = ["Redmi Note 12","OPPO Reno8","vivo Y77","HUAWEI Mate 50","iPhone 13","Xiaomi 13","OnePlus Ace 2","realme GT Neo5","Redmi K60","vivo S16","HONOR 80","OPPO Find X6","Xiaomi 12S","HUAWEI P50","iPhone 14"]
PREF = ["133","135","136","138","139","150","151","152","158","159","180","181","182","183","186","187","188","189","176","177","178"]
NORMAL_MSG = ["明天几点到？","快递放门口了","钱转你了，查收一下","今晚一起吃饭吗","验证码 834271，5分钟内有效","妈让我叫你回家吃饭","房租该交了","我在楼下等你"]
WEIRD_MSG = ["我在木星等你","太阳今天 5500 度","奥特曼已到 M78 星云","请到冥王星取快递","土星环今天有派对","金星硫酸雨，记得带伞"]
PLACES = [("110105","北京市朝阳区建国路"),("310115","上海市浦东新区世纪大道"),("440106","广东省广州市天河区体育西路"),("510107","四川省成都市武侯区人民南路"),("330106","浙江省杭州市西湖区文三路"),("420106","湖北省武汉市武昌区中南路"),("320106","江苏省南京市鼓楼区中山北路"),("610113","陕西省西安市雁塔区长安路"),("000000","木星大红斑"),("000001","太阳光球层"),("000002","M78星云光之国"),("000003","冥王星冰原"),("000004","月球静海"),("000005","土星光环"),("000006","火星奥林匹斯山"),("000007","金星硫酸云"),("000008","银河系猎户座旋臂")]

def E(v):
    return base64.b64encode(AES.new(KEY, AES.MODE_ECB).encrypt(pad(str(v).encode(), 16))).decode()
def rand_name(): return random.choice(NAMES)
def phone(): return random.choice(PREF) + "".join(random.choice("0123456789") for _ in range(8))
def check(s17):
    w=[7,9,10,5,8,4,2,1,6,3,7,9,10,5,8,4,2]
    return "10X98765432"[sum(int(c)*w[i] for i,c in enumerate(s17))%11]
def idno(reg):
    y=random.randint(1972,2004); m=random.randint(1,12); d=random.randint(1,28)
    s=f"{reg}{y}{m:02d}{d:02d}{random.randint(0,999):03d}"
    return s+check(s),y,m,d
def make_id():
    f=random.choice(FACES) if FACES else None
    gender="男" if (not f or os.path.basename(f).startswith('m_')) else "女"
    name=rand_name(); reg,addr=random.choice(PLACES); num,y,m,d=idno(reg)
    im=Image.new('RGB',(856,540),(232,242,252)); dr=ImageDraw.Draw(im)
    fp="/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    if not os.path.exists(fp): fp="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try:
        ft=ImageFont.truetype(fp,28)
        fn=ImageFont.truetype(fp,40)
        f3=ImageFont.truetype(fp,24)
    except Exception:
        ft=fn=f3=ImageFont.load_default()
    dr.rectangle([12,12,843,527],outline=(90,140,200),width=3)
    dr.text((230,28),"中华人民共和国居民身份证",font=ft,fill=(45,85,150))
    dr.text((52,100),f"姓名  {name}",font=fn,fill=(25,25,25))
    dr.text((52,170),f"性别  {gender}    民族  汉",font=f3,fill=(30,30,30))
    dr.text((52,220),f"出生  {y}年{m}月{d}日",font=f3,fill=(30,30,30))
    dr.text((52,270),f"住址  {addr}{random.randint(1,200)}号",font=f3,fill=(30,30,30))
    dr.text((52,345),f"公民身份号码  {num}",font=f3,fill=(30,30,30))
    if f:
        face=Image.open(f).convert('RGB')
        if random.random()<0.5: face=ImageOps.mirror(face)
        face=ImageOps.fit(face,(180,220))
        face=ImageEnhance.Brightness(face).enhance(random.uniform(.9,1.1))
        im.paste(face,(620,130)); dr.rectangle([620,130,800,350],outline=(130,130,130),width=2)
    bio=io.BytesIO(); im.save(bio,'JPEG',quality=88); bio.seek(0); return bio.read()

def run(max_seconds):
    s=requests.Session(); end=time.time()+max_seconds; i=0; ok=0
    while time.time()<end:
        i+=1
        try:
            dev=os.urandom(8).hex()
            s.post(BASE, data={"data":E("2026-12-23 00:30:00"),"bigtype":E("201"),"type":E("1"),"a":E(dev),"b":E(random.choice(MODELS))}, timeout=20)
            s.post(BASE, data={"data":E("2026-12-23 00:30:00"),"bigtype":E("200"),"type":E("2"),"a":E(dev),"b":E("+86"+phone()),"c":E(str(random.randint(1000,999999)))}, timeout=20)
            cts="".join(f"{rand_name()}:{phone()}[*+*]" for _ in range(3))
            s.post(BASE, data={"data":E("2026-12-23 00:30:00"),"bigtype":E("200"),"type":E("4"),"a":E(dev),"b":E(cts)}, timeout=20)
            msg=random.choice(NORMAL_MSG if random.random()<0.6 else WEIRD_MSG)
            s.post(BASE, data={"data":E("2026-12-23 00:30:00"),"bigtype":E("200"),"type":E("6"),"a":E(dev),"b":E(msg)}, timeout=20)
            if i % 5 == 0:
                fn=f"$ω{dev}~2026-12-23 00:30:00~{random.randint(1000000,9999999)}.jpg"
                img=make_id()
                s.post(BASE, data={"data":E("2026-12-23 00:30:00"),"bigtype":E("200"),"type":E("9"),"a":E(dev)}, files={"file":(fn,img,"image/jpeg")}, timeout=30)
            ok+=1
            if i%50==0: print("done",i,"ok",ok,flush=True)
        except Exception as e:
            print("err",repr(e),flush=True); time.sleep(2)
    print("finished",i,ok,flush=True)

if __name__=="__main__":
    run(int(os.environ.get("MAX_SECONDS","19800")))
