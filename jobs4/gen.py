import json
H=lambda e,tag=None,fx=None,side=None:{k:v for k,v in dict(type='hero',emoji=e,tag=tag,fx=fx,side=side).items() if v is not None}
S=lambda v,unit,label,e,frm=0,hot=False,prefix='':dict(type='stat',value=v,unit=unit,label=label,emoji=e,hot=hot,**{'from':frm},prefix=prefix)
V=lambda l,ll,r,rl,mid='VS':dict(type='versus',left=l,leftLabel=ll,right=r,rightLabel=rl,mid=mid)
M=lambda e,label,frm,to,unit='%',mx=100:{'type':'meter','emoji':e,'label':label,'from':frm,'to':to,'unit':unit,'max':mx}
def sc(clock,vo,visual,bg=None):
    d=dict(clock=clock,vo=vo,visual=visual)
    if bg: d['bg']=bg
    return d
J={}
J['nospin']=("What if Earth stopped spinning? 🌍 #shorts","What if Earth *stopped* *spinning?*","space",[
 sc("0 SEC","If Earth stopped spinning, you wouldn't stop. In Britain, you'd fly east at a thousand kilometres an hour.",H("🌍","STOPPED","flash")),
 sc("1 SEC","At the equator it's even worse. Sixteen hundred kilometres an hour. Buildings, trees and cars all flung sideways.",S(1670," km/h","Spin speed at the equator","🌀"),"fire"),
 sc("1 HOUR","The oceans keep moving too. Giant waves sweep right across the continents.",H("🌊",fx="shake"),"ocean"),
 sc("1 YEAR","Survive that, and one day now lasts a whole year. Six months of daylight, then six months of night.",V("☀️","6 months day","🌑","6 months night","+")),
 sc("THE TWIST","The twist? The oceans slowly drain towards the poles, leaving one giant continent around the middle. So, what if Earth stopped spinning?",H("🗺️","NEW WORLD"))])
J['sneeze']=("What if you held in a sneeze? 🤧 #shorts","What if you *held in* a *sneeze?*","toxic",[
 sc("0 SEC","In 2018, a man in Leicester held in a sneeze and tore a hole in his throat. Here's how.",H("🤧","HELD IN","flash")),
 sc("0.1 SEC","A sneeze blasts out of you so hard, the droplets can fly up to eight metres.",S(8," m","Sneeze spray distance","💨")),
 sc("BLOCKED","Pinch your nose and shut your mouth, and all that pressure has nowhere to go.",H("😤","PRESSURE","shake")),
 sc("1 SEC","It can force air into your ears, your eyes, even the soft tissue in your neck.",H("👂",side=["👁️","🫁"])),
 sc("1 WEEK","He spent a week in hospital, fed through a tube, barely able to speak or swallow.",H("🏥","7 DAYS")),
 sc("THE TWIST","The twist? Doctors say it's rare. Your body is built to let it out, so let it out. So, what if you held in a sneeze?",V("🤧","Let it out","😤","Hold it in",">"))])
J['santa']=("What if Santa delivered every present in one night? 🎅 #shorts","What if *Santa* delivered every present in *one night?*","night",[
 sc("CHRISTMAS EVE","Santa has one night to visit every child on Earth. The maths is terrifying.",H("🎅","1 NIGHT","flash")),
 sc("32 HOURS","There are around two billion children on Earth. Thanks to time zones, he gets about thirty two hours.",S(2," BILLION","Children on Earth","🧒")),
 sc("EVERY SECOND","That's about seven thousand homes every single second.",S(7000,"","Homes per second","🏠")),
 sc("FULL SPEED","To pull that off, the sleigh would fly at around a thousand kilometres every second.",S(1000," km/s","Sleigh speed","🦌",hot=True),"fire"),
 sc("0.1 SEC","At that speed, air friction would set the reindeer on fire in a split second.",H("🔥","TOO FAST","shake"),"fire"),
 sc("THE TWIST","The twist? Each stop would last less than a thousandth of a second. No time for a mince pie. So, what if Santa delivered every present in one night?",H("🥧","NO TIME"))])
J['icewater']=("What if you fell into freezing water? 🥶 #shorts","What if you fell into *freezing* *water?*","ice",[
 sc("0 SEC","Fall into freezing water and the first minute is the most dangerous. But not because of the cold.",H("🥶","COLD SHOCK","flash")),
 sc("1 SEC","Your body gasps without you choosing to. If your head's under the water, you breathe it in.",H("😮‍💨",fx="shake")),
 sc("1 MIN","Your heart races and you can't control your breathing. This is cold shock, and it peaks in the first minute.",S(1," MIN","Cold shock peak","💓",hot=True)),
 sc("10 MIN","After about ten minutes your arms and legs stop working properly. Swimming gets almost impossible.",M("💪","Muscle power",100,10)),
 sc("1 HOUR","Real hypothermia, where your core gets dangerously cold, can take up to an hour.",H("🧊","1 HOUR")),
 sc("THE TWIST","The twist? Lifeguards say don't swim. Lean back and float for one minute, until the gasping stops. So, what if you fell into freezing water?",V("🏊","Fight it","🛟","Float",">"))])
J['xmasdinner']=("What if you ate 6,000 calories on Christmas Day? 🦃 #shorts","What if you ate *6,000 calories* on *Christmas Day?*","gold",[
 sc("CHRISTMAS DAY","Some estimates say Brits eat around six thousand calories on Christmas Day. That's nearly three days of food.",S(6000,"","Calories on Christmas Day","🦃")),
 sc("4 PM","And that sleepy feeling isn't the turkey. Scientists say it's mostly the sheer size of the meal.",H("😴","NOT THE TURKEY")),
 sc("BURN IT OFF","To burn six thousand calories, you'd have to walk about sixty miles.",S(60," miles","Walk to burn it off","🚶")),
 sc("BOXING DAY","But one big day won't make you fat. A pound of fat takes about three and a half thousand extra calories.",H("⚖️","+1 LB")),
 sc("NEXT MORNING","So Christmas Day adds roughly one pound. The jump on the scales next morning is mostly water and food.",M("💧","Scale jump that's water",0,80)),
 sc("THE TWIST","The real danger? The leftovers. Boxing Day, then the day after that. So, what if you ate six thousand calories on Christmas Day?",H("🥪","LEFTOVERS","shake"))])
J['whale']=("What if a whale swallowed you? 🐋 #shorts","What if a *whale* *swallowed* you?","ocean",[
 sc("0 SEC","In 2021, a lobster diver in Massachusetts got swallowed by a humpback whale. And he lived.",H("🐋","GULP","flash")),
 sc("5 SEC","Michael Packard said everything went black. He could feel the whale's muscles squeezing him.",H("🌑",fx="shake"),"night"),
 sc("15 SEC","He was still breathing through his scuba gear, and he was sure he was going to die.",H("🤿","STILL ALIVE")),
 sc("30 SEC","Then the whale shot to the surface, shook its head, and spat him out.",H("💦","SPAT OUT","flash")),
 sc("WHY?","A humpback's throat is far too narrow for a person. It eats tiny fish and krill. He was a mistake.",V("🐋","Humpback","🦐","Krill",">")),
 sc("THE TWIST","The twist? A sperm whale could swallow you whole, and inside its stomach there's no air at all. So, what if a whale swallowed you?",H("🐳","NO AIR"),"night")])
J['hiccups']=("What if you never stopped hiccuping? 😖 #shorts","What if you *never* stopped *hiccuping?*","toxic",[
 sc("YEAR 0","One man hiccuped for sixty eight years straight. Here's what that's like.",H("😖","HIC!","flash")),
 sc("1922","Charles Osborne started hiccuping in 1922 while lifting a pig. He didn't stop until 1990.",H("🐖","1922")),
 sc("68 YEARS","That's an estimated four hundred and thirty million hiccups.",S(430," MILLION","Hiccups","😵")),
 sc("WHY?","A hiccup is your diaphragm twitching, then your vocal cords snapping shut. That snap is the hic.",H("🫁",fx="shake")),
 sc("LIFE","He still got married twice and had eight children. Hiccuping the whole time.",H("👨‍👩‍👧",side=["💍","👶","👶"])),
 sc("THE TWIST","The twist? About a year after his hiccups finally stopped, he died. So, what if you never stopped hiccuping?",H("🕊️","1991"),"night")])
J['planefall']=("What if you fell out of a plane with no parachute? 🪂 #shorts","What if you fell out of a *plane* with *no parachute?*","sky",[
 sc("0 SEC","You fall out of a plane, ten kilometres up. You've got about three minutes before you hit the ground.",H("🧍","NO CHUTE","fall")),
 sc("15 SEC","You speed up to around two hundred kilometres an hour, then stop getting faster. The air pushes back.",S(200," km/h","Top falling speed","💨")),
 sc("30 SEC","Up there it's minus fifty and the air is thin. You might pass out, then wake up lower down.",H("🥶","-50°C")),
 sc("2 MIN","Your best chance? Something soft and sloped. Deep snow, trees, a hillside.",H("🌲",side=["❄️","⛰️"])),
 sc("1972","In 1972, flight attendant Vesna Vulović fell over ten kilometres, still inside part of the plane, and survived.",S(10160," m","Her fall","✈️")),
 sc("THE TWIST","The twist? She still holds the world record, and she couldn't remember any of it. So, what if you fell out of a plane with no parachute?",H("🏆","RECORD"))])
J['knuckles']=("What if you cracked your knuckles every day? ✊ #shorts","What if you *cracked your knuckles* every *day?*","gold",[
 sc("DAY 0","Everyone says cracking your knuckles gives you arthritis. One doctor spent sixty years testing it.",H("✊","CRACK!","flash")),
 sc("THE POP","That pop is a gas bubble forming in the fluid inside your joint. It's not your bones grinding.",H("🫧",fx="grow")),
 sc("20 MIN","That's why you can't crack the same knuckle again straight away. It needs around twenty minutes to reset.",S(20," MIN","Until it cracks again","⏱️")),
 sc("60 YEARS","Doctor Donald Unger cracked the knuckles on his left hand every day for sixty years. Never his right.",H("👨‍⚕️","60 YEARS")),
 sc("RESULT","Then he compared his hands. No arthritis in either one.",V("✋","Cracked","🤚","Never cracked","=")),
 sc("THE TWIST","The twist? He won an Ig Nobel prize for it. So, what if you cracked your knuckles every day?",H("🏆","IG NOBEL"))])
J['iss']=("What if you lived in space for a year? 👨‍🚀 #shorts","What if you lived in *space* for a *year?*","space",[
 sc("DAY 0","Astronaut Scott Kelly spent a year in space. His twin brother stayed on Earth. Then NASA compared them.",V("👨‍🚀","Scott","🧑","Mark","VS")),
 sc("DAY 340","Scott came back about five centimetres taller. With no gravity, his spine stretched out.",S(5," cm","Taller","📏")),
 sc("EVERY MONTH","Without gravity, astronauts lose around one percent of their bone every month.",M("🦴","Bone",100,88)),
 sc("EVERY DAY","Fluid floats up to your head. Your face puffs up and your eyeballs can change shape.",H("👁️",fx="grow")),
 sc("EVERY DAY","And he saw sixteen sunrises every single day.",S(16,"","Sunrises a day","🌅")),
 sc("THE TWIST","The twist? Because he moved so fast, he aged a tiny fraction of a second less than his twin. So, what if you lived in space for a year?",H("⏳","YOUNGER"))])
J['blink']=("What if you stopped blinking? 👁️ #shorts","What if you *stopped* *blinking?*","night",[
 sc("0 SEC","Try not to blink while you watch this. Your eyes are already drying out.",H("👁️","DON'T BLINK","flash")),
 sc("1 MIN","You normally blink around fifteen times a minute, and each blink lasts about a tenth of a second.",S(15,"/min","Normal blinks","😑")),
 sc("10 SEC","Stop, and in about ten seconds your eyes start to sting as the tear film breaks up.",H("🏜️",fx="shake")),
 sc("HOURS","Then they water like crazy trying to fix it. After hours, the front of your eye could get scratched and infected.",H("😭","DAMAGE")),
 sc("A LIFETIME","Add it up, and about ten percent of your waking life is spent with your eyes shut.",S(10,"%","Of your day, eyes shut","😴")),
 sc("THE TWIST","The twist? You never notice, because your brain deletes every blink from your vision. Did you blink yet? So, what if you stopped blinking?",H("🧠","DELETED"))])
J['coldest']=("What if you lived in the coldest town on Earth? 🥶 #shorts","What if you lived in the *coldest town* on *Earth?*","ice",[
 sc("JANUARY","In winter it's around minus fifty in this Russian village, and about five hundred people live there.",H("🏘️","-50°C","flash")),
 sc("RECORD","Oymyakon once hit minus sixty seven point seven. The coldest ever recorded where people live.",S(-67.7,"°C","Record low","🌡️")),
 sc("OUTSIDE","Step outside and your eyelashes freeze. Your breath crackles as it turns to ice.",H("🥶",side=["❄️","❄️","❄️"])),
 sc("ALL DAY","Cars are left running all day, because if the engine stops, it might not start again until spring.",H("🚗","ENGINE ON")),
 sc("THE GROUND","The ground is frozen solid, so to dig a grave they light fires to thaw it first.",H("🔥",fx="shake"),"fire"),
 sc("THE TWIST","The twist? School only closes when it's colder than about minus fifty two. So, what if you lived in the coldest town on Earth?",H("🏫","STILL OPEN"))])
J['reaper']=("What if you ate the world's hottest chilli? 🌶️ #shorts","What if you ate the world's *hottest* *chilli?*","fire",[
 sc("0 SEC","The world's hottest chilli is hundreds of times hotter than a jalapeño. Here's what happens when you eat one.",H("🌶️","HOTTEST","flash")),
 sc("5 SEC","Your mouth isn't really burning. A chemical called capsaicin tricks your heat nerves, so your brain thinks you're on fire.",H("🔥",fx="grow")),
 sc("30 SEC","Your eyes stream, your nose runs, you sweat, and your heart speeds up. Your body's trying to cool down.",H("😭",side=["💧","💦","💧"])),
 sc("1 MIN","Water just spreads it around. Milk works better, because it helps wash the capsaicin away.",V("💧","Water","🥛","Milk",">")),
 sc("2018","In 2018, a man in a chilli contest got thunderclap headaches after eating a Carolina Reaper.",H("🤕","HOSPITAL","shake")),
 sc("THE TWIST","The twist? Your brain releases endorphins to fight the pain. That's why some people get hooked on spicy food. So, what if you ate the world's hottest chilli?",H("🧠","HOOKED"))])
J['teeth']=("What if you stopped brushing your teeth? 🦷 #shorts","What if you *stopped* brushing your *teeth?*","toxic",[
 sc("DAY 1","Stop brushing your teeth, and within a day there's a sticky film of bacteria on every tooth.",H("🦷","DAY 1","flash")),
 sc("RIGHT NOW","Your mouth is home to around seven hundred kinds of bacteria, and they love sugar.",S(700,"","Kinds of mouth bacteria","🦠")),
 sc("DAY 3","Within a few days that plaque starts hardening into tartar. A toothbrush can't get it off.",H("🪨","TARTAR")),
 sc("WEEK 2","Your gums go red and swollen, and start bleeding. That's gum disease starting.",H("🩸",fx="shake")),
 sc("YEARS","Leave it for years, and your gums pull away. Teeth can loosen and fall out.",M("🦷","Teeth left",32,20,"",32)),
 sc("THE TWIST","The twist? Gum disease has been linked to heart disease. Brushing might protect more than your smile. So, what if you stopped brushing your teeth?",H("❤️","LINKED"))])
for k,(t,q,th,scenes) in J.items():
    json.dump(dict(title=t,question=q,theme=th,voice="am_echo",speed=1.15,gap=0.1,scenes=scenes),open(f'/root/jobs3/{k}.json','w'),ensure_ascii=False,indent=1)
print(len(J))
