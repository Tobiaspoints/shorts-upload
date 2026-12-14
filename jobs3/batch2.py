import json
V="am_echo"
def S(t,q,theme,scenes): return dict(title=t,question=q,theme=theme,voice=V,speed=1.15,gap=0.1,scenes=[dict(clock=c,vo=v,visual=vis,**({'bg':b} if b else {})) for c,v,vis,b in scenes])
H=lambda e,tag=None,fx=None,side=None: {k:v for k,v in dict(type='hero',emoji=e,tag=tag,fx=fx,side=side).items() if v is not None}
ST=lambda val,unit,label,emoji=None,hot=False,frm=0,prefix='': dict(type='stat',value=val,unit=unit,label=label,emoji=emoji,hot=hot,**{'from':frm},prefix=prefix)
VS=lambda l,ll,r,rl,mid='VS': dict(type='versus',left=l,leftLabel=ll,right=r,rightLabel=rl,mid=mid)
M=lambda e,label,frm,to,unit='%',mx=100: dict(type='meter',emoji=e,label=label,**{'from':frm},to=to,unit=unit,max=mx)
SW=lambda *items: dict(type='swarm',items=list(items))
J={}
J['orbit']=S("What if Earth stopped orbiting the Sun? ☀️ #shorts","What if Earth *stopped* orbiting the *Sun?*","space",[
 ("DAY 0","If Earth stopped orbiting the Sun, you'd have about two months left. But you wouldn't feel a thing at first.",H("🌍",fx="flash",tag="STOPPED"),None),
 ("DAY 1","Right now we fly around the Sun at thirty kilometres every second. That speed is the only thing stopping us falling in.",ST(30,' km/s','Earth\'s orbit speed',"🚀"),None),
 ("DAY 20","Without it, the Sun's gravity pulls us straight in. Slowly at first, then faster every day.",H("☀️",fx="grow"),"fire"),
 ("DAY 50","The Sun fills more and more of the sky. Oceans start to boil. Everything outside burns.",M("🌊","Oceans",100,0),"fire"),
 ("DAY 65","After about sixty five days, Earth hits the Sun and is swallowed whole.",H("💥",fx="shake",tag="DAY 65"),"fire"),
 ("THE TWIST","And the Sun? It barely notices. We'd be like a raindrop falling into the ocean. So, what if Earth stopped orbiting the Sun?",VS("☀️","The Sun","🌍","Us",mid='>'),"space")])
J['hastings']=S("What if you took a modern tank to 1066? ⚔️ #shorts","What if you took a *tank* to *1066?*","fire",[
 ("1066 AD","You drive a modern tank into the Battle of Hastings. Thousands of knights charge. But they're not your biggest problem.",VS("🪖","Modern tank","⚔️","7,000 knights"),None),
 ("MINUTE 1","Arrows and swords bounce right off. Nothing in 1066 can scratch it.",H("🛡️",tag="NO DAMAGE",side=["🏹","🗡️","🪓"]),None),
 ("MINUTE 5","The noise alone would be terrifying. Most of these soldiers had never heard anything louder than thunder.",H("🔊",fx="shake",tag="BOOM"),None),
 ("HOUR 3","But here's the problem. A tank like this burns a litre of fuel every few hundred metres.",M("⛽","Fuel",100,40),None),
 ("DAY 2","And the nearest petrol station opens in about eight hundred and fifty years.",ST(850,' yrs','until the first petrol station',"🛢️",hot=True),"night"),
 ("THE END","The tank becomes the world's heaviest statue. So, would you still take a tank to 1066?",H("🗿",tag="STUCK"),"night")])
J['blackhole']=S("What if Earth turned into a black hole? 🕳️ #shorts","What if *Earth* became a *black hole?*","space",[
 ("0.0 SEC","If Earth turned into a black hole, it would be smaller than a marble. But the Moon wouldn't even notice.",H("🌍",fx="shrink"),None),
 ("0.1 SEC","To make a black hole, you squeeze all of Earth's mass down to about two centimetres across.",ST(2,' cm','Earth\'s new size',"🔮"),None),
 ("1 SEC","Everything on the surface, you, the oceans, the cities, gets pulled in and crushed.",H("🕳️",fx="shake",tag="CRUSHED",side=["🏙️","🌊","🧍"]),None),
 ("1 DAY","But the Moon keeps orbiting exactly as before. Same mass, same gravity, from far away.",VS("🌕","Moon","🕳️","Tiny Earth",mid='↻'),None),
 ("1 YEAR","And the black hole still goes around the Sun, every 365 days, like nothing happened.",H("☀️",side=["🕳️"]),"gold"),
 ("THE TWIST","From space, the only clue would be a missing blue planet. So, what if Earth became a black hole?",H("👀",tag="WHERE?"),None)])
J['asteroid']=S("What if an asteroid as big as Everest hit London? ☄️ #shorts","What if an *Everest-sized* asteroid hit *London?*","fire",[
 ("T-10 SEC","An asteroid as big as Mount Everest is about to hit London. This exact thing has happened before. Ask the dinosaurs.",H("☄️",fx="fall",tag="9 KM WIDE"),"space"),
 ("IMPACT","It hits at around twenty kilometres per second. London is gone in an instant.",H("💥",fx="flash",tag="IMPACT"),None),
 ("1 MIN","The crater could be nearly two hundred kilometres wide. That's most of south east England.",ST(180,' km','crater width',"🕳️",hot=True),None),
 ("1 HOUR","Molten rock rains down across the planet and sets forests on fire.",H("🔥",fx="shake",side=["🌲","🌲","🌲"]),None),
 ("1 YEAR","Then dust blocks out the Sun. Crops fail everywhere. This is roughly what wiped out the dinosaurs.",M("☀️","Sunlight",100,10),"night"),
 ("THE TWIST","The good news? NASA tracks rocks this big, and none of the known ones are heading our way. So, what if it hit London?",H("🔭",tag="WATCHING"),"space")])
J['dinos']=S("What if dinosaurs were alive today? 🦖 #shorts","What if *dinosaurs* were alive *today?*","night",[
 ("DAY 1","Dinosaurs are back, today. Your first problem isn't the T. rex. It's the bugs and germs they've never met.",H("🦖",fx="shake",tag="THEY'RE BACK"),None),
 ("DAY 1","A T. rex could bite with over three tonnes of force. Enough to crush a car.",ST(3,' tonnes','bite force',"🦷",hot=True),None),
 ("WEEK 1","The giant plant eaters would strip forests and farms bare. A big sauropod ate hundreds of kilos a day.",H("🦕",side=["🌳","🌽","🥬"]),None),
 ("MONTH 1","But modern germs, plants and weather are all new to them. Many would get sick fast.",H("🦠",tag="NO IMMUNITY"),"toxic"),
 ("YEAR 1","Here's the twist. Dinosaurs never fully left. Birds are living dinosaurs.",VS("🦖","T. rex","🐔","Chicken",mid='='),None),
 ("NOW","So the closest thing to a T. rex might be in your fridge. So, what if dinosaurs were alive today?",H("🍗",tag="RELATIVE"),None)])
J['spin']=S("What if Earth spun 10 times faster? 🌀 #shorts","What if Earth spun *10x faster?*","space",[
 ("0 SEC","If Earth spun ten times faster, a whole day would last less than two and a half hours. And you'd feel lighter.",ST(2.4,' hrs','one day',"🕑"),None),
 ("1 MIN","The equator would be racing at over sixteen thousand kilometres an hour.",ST(16700,' km/h','speed at the equator',"🌍",hot=True),None),
 ("1 HOUR","Spinning that fast flings things outward. At the equator you'd weigh about a third less.",M("⚖️","Your weight",100,66),"sky"),
 ("1 DAY","The oceans rush to the middle of the planet, drowning the tropics and draining the poles.",H("🌊",fx="shake",tag="FLOOD"),"ocean"),
 ("1 WEEK","And the winds? Constant storms stronger than any hurricane we've ever seen.",H("🌪️",fx="spin",side=["💨","⛈️","💨"]),"sky"),
 ("THE TWIST","Spin it seventeen times faster and things at the equator would float away. So, what if Earth spun ten times faster?",H("🧍",fx="fall",tag="FLOATING"),"space")])
J['trench']=S("What if you swam to the bottom of the ocean? 🌊 #shorts","What if you swam to the *bottom* of the *ocean?*","ocean",[
 ("0 M","You dive towards the deepest point on Earth, eleven kilometres down. You won't make it far. Here's why.",ST(11,' km','to the bottom',"🤿"),None),
 ("100 M","At a hundred metres the light is fading and the pressure is already eleven times stronger than on the surface.",M("☀️","Light",100,5),None),
 ("1 KM","At one kilometre it's pitch black. Only glowing animals light the water.",H("🐙",side=["🦑","🐟","✨"]),"night"),
 ("4 KM","The water is near freezing. Without a sub, your lungs would have collapsed long ago.",H("🫁",fx="shrink",tag="CRUSHED"),None),
 ("11 KM","At the bottom, the pressure is over a thousand times the surface. Like a car parked on every thumb.",ST(1000,'x','surface pressure',"🚗",hot=True,frm=1),None),
 ("THE TWIST","And yet, tiny animals live down here, totally fine. So, what if you swam to the bottom of the ocean?",H("🦐",tag="ALIVE"),None)])
J['phone']=S("What if you took a smartphone to medieval England? 📱 #shorts","What if you took a *phone* to *medieval England?*","night",[
 ("1300 AD","You land in medieval England with a fully charged phone. You've got about one day before it becomes useless. Unless...",H("📱",fx="flash",tag="100%"),None),
 ("HOUR 1","No signal, no internet, no maps. Satellites won't exist for over six hundred years.",H("📵",tag="NO SIGNAL"),None),
 ("HOUR 2","But your camera and torch would look like magic. And that's dangerous.",H("🔦",fx="shake",side=["👀","🙀","⛪"]),None),
 ("HOUR 12","Your battery is dying, and the first electric power station is five centuries away.",M("🔋","Battery",100,3),None),
 ("THE TRICK","Your best move? Use it while it lasts. Your calculator, offline notes and photos could make you the smartest person in the country.",H("🧠",tag="GENIUS"),"gold"),
 ("DAY 2","Then it's just a very shiny rock. So, what if you took a phone to medieval England?",H("🪨",tag="0%"),None)])
J['jupiter']=S("What if Earth was as big as Jupiter? 🪐 #shorts","What if Earth was as *big* as *Jupiter?*","space",[
 ("0 SEC","If Earth was the size of Jupiter, you'd instantly weigh eleven times more. And that would be fatal.",ST(11,'x','your weight',"⚖️",hot=True,frm=1),None),
 ("1 SEC","A seventy kilo person would suddenly weigh like a small car. You couldn't stand up.",VS("🧍","70 kg","🚗","770 kg",mid='→'),None),
 ("10 SEC","Your heart can't pump blood up to your brain. You'd black out almost immediately.",H("🫀",fx="shake",tag="BLACKOUT"),"fire"),
 ("1 HOUR","Trees snap, buildings collapse, mountains sink under their own weight.",H("🏚️",fx="shake",side=["🌲","🏔️","🏢"]),None),
 ("1 YEAR","Any life that survived would be short, flat and incredibly strong.",H("🐢",tag="FLAT LIFE"),"toxic"),
 ("THE TWIST","And the real Jupiter? It doesn't even have a surface to stand on. So, what if Earth was as big as Jupiter?",H("🪐",fx="spin"),"gold")])
J['lightning']=S("What if you got struck by lightning? ⚡ #shorts","What if you got *struck* by *lightning?*","night",[
 ("0.000 SEC","A lightning bolt is heading straight for you. It's five times hotter than the surface of the Sun. But you'd probably survive.",H("⚡",fx="flash",tag="STRIKE"),None),
 ("0.001 SEC","Up to three hundred million volts hit you in a fraction of a second.",ST(300,' million V','in one bolt',"⚡",hot=True),None),
 ("0.01 SEC","Most of the current flows over your skin, not through you. Sweat and rain can even help.",H("🧍",fx="shake",side=["💧","⚡","💧"]),None),
 ("1 SEC","It can blow off your shoes and leave a strange tree shaped pattern on your skin.",H("👟",fx="fall",tag="BLOWN OFF"),None),
 ("1 MONTH","Around nine in ten people who get struck survive, though many have lasting injuries.",M("🧑‍⚕️","Survive",0,90),"sky"),
 ("THE TWIST","One park ranger was struck seven times, and lived. So, what if you got struck by lightning?",ST(7,'x','times struck',"🎯",frm=1),None)])
J['titanic']=S("What if the Titanic never sank? 🚢 #shorts","What if the *Titanic* never *sank?*","ocean",[
 ("APRIL 1912","The Titanic misses the iceberg by a few metres and sails on to New York. You'd think it would be famous forever. It wouldn't.",H("🚢",fx="flash",tag="MISSED IT"),None),
 ("1912","It arrives in New York, one of the biggest ships in the world. But nobody remembers ships that arrive on time.",H("🗽",side=["🚢","🎉"]),"sky"),
 ("1914","It would likely have been turned into a troop ship for World War One, like its sister ships.",H("🪖",tag="WAR SHIP"),"night"),
 ("1935","Its sister ship Olympic sailed for over twenty years, then was scrapped for metal.",ST(24,' yrs','Olympic\'s career',"⚓"),None),
 ("1930s","So the Titanic would probably have been scrapped too. No film, no song, no legend.",H("🔩",fx="shake",tag="SCRAPPED"),"fire"),
 ("THE TWIST","The sinking is the only reason we remember it. So, what if the Titanic never sank?",H("🎬",tag="NO MOVIE"),None)])
J['moonclose']=S("What if the Moon was as close as the Space Station? 🌕 #shorts","What if the *Moon* was *400 km* away?","space",[
 ("0 SEC","If the Moon was as close as the Space Station, it would fill the whole sky. But it wouldn't stay a moon for long.",H("🌕",fx="grow"),None),
 ("1 MIN","It's normally three hundred and eighty thousand kilometres away. Now it's just four hundred.",ST(400,' km','to the Moon',"📏",hot=True,frm=384000),None),
 ("1 HOUR","Earth's gravity pulls the near side harder than the far side. The Moon starts to crack.",H("🌗",fx="shake",tag="CRACKING"),None),
 ("1 DAY","Ocean tides would be enormous, flooding coasts around the world.",H("🌊",fx="shake",side=["🏖️","🏘️"]),"ocean"),
 ("1 YEAR","Eventually the Moon is torn apart into a giant ring around Earth, like Saturn's.",H("🪐",fx="spin",tag="RINGS"),None),
 ("THE TWIST","Meteors from the ring would rain down for ages. So, what if the Moon was as close as the Space Station?",H("☄️",fx="fall",side=["☄️","☄️"]),None)])
J['ant']=S("What if you shrank to the size of an ant? 🐜 #shorts","What if you shrank to the size of an *ant?*","toxic",[
 ("0 SEC","You've just shrunk to the size of an ant. You could survive falling off a skyscraper. But a raindrop could kill you.",H("🐜",fx="shrink",tag="TINY"),None),
 ("1 MIN","Tiny things fall slowly because air resistance beats gravity. You'd float down and land fine.",H("🏢",side=["🧍"],tag="NO DAMAGE"),"sky"),
 ("1 HOUR","But water is a trap. Surface tension makes a single drop feel like glue you can't escape.",H("💧",fx="shake",tag="TRAPPED"),"ocean"),
 ("2 HOURS","You lose body heat so fast you'd need to eat almost constantly just to stay warm.",M("🌡️","Body heat",100,30),"ice"),
 ("DAY 1","And a house spider is now the size of a lion.",VS("🧍","You","🕷️","Spider"),"night"),
 ("THE TWIST","At least your weekly food shop would be one crumb. So, what if you shrank to the size of an ant?",H("🍞",tag="1 CRUMB"),None)])
J['vesuvius']=S("What if Vesuvius erupted today? 🌋 #shorts","What if *Vesuvius* erupted *today?*","fire",[
 ("HOUR 0","The volcano that buried Pompeii is still active. And today around three million people live in its shadow.",ST(3,' million','people nearby',"🏘️",hot=True),None),
 ("HOUR 1","It blasts a column of ash and rock tens of kilometres into the sky.",H("🌋",fx="flash",tag="ERUPTION"),None),
 ("HOUR 6","The deadliest part is the pyroclastic flow. Gas and ash hotter than an oven, moving faster than a car.",H("🔥",fx="shake",side=["💨","🏘️"]),None),
 ("PLAN","Italy has an evacuation plan. Move around seven hundred thousand people out in about three days.",ST(700000,'','people to evacuate',"🚌"),"night"),
 ("THE RISK","Scientists watch it every second for warning signs, which Pompeii never had.",H("📡",tag="WATCHED"),"night"),
 ("THE TWIST","In 79 AD, people didn't even know it was a volcano. So, what if Vesuvius erupted today?",H("🏛️",tag="79 AD"),None)])
J['magnetic']=S("What if Earth lost its magnetic field? 🧲 #shorts","What if Earth lost its *magnetic field?*","space",[
 ("0 SEC","Earth's magnetic field just switched off. You can't see it. But Mars shows us what happens next.",H("🧲",fx="flash",tag="OFF"),None),
 ("1 MIN","Every compass on Earth stops pointing north. Birds and sea turtles that navigate with it get lost.",H("🧭",fx="spin",side=["🐦","🐢"]),None),
 ("1 DAY","The Sun's particles slam into our atmosphere. Northern lights appear all over the world.",H("🌌",side=["✨","✨","✨"],tag="AURORAS"),"night"),
 ("1 YEAR","Satellites and power grids get hit harder by solar storms. Pilots and astronauts get more radiation.",H("🛰️",fx="shake",tag="DAMAGED"),None),
 ("MILLIONS OF YEARS","Slowly, the solar wind strips away our air. That's likely what happened to Mars.",VS("🌍","Earth","🔴","Mars",mid='→'),"fire"),
 ("THE TWIST","The thing keeping our sky is invisible. So, what if Earth lost its magnetic field?",H("🛡️",tag="INVISIBLE"),None)])
J['sun']=S("What if you tried to fall into the Sun? ☀️ #shorts","What if you tried to *fall* into the *Sun?*","fire",[
 ("LAUNCH","You'd think falling into the Sun is easy. It's actually harder than leaving the solar system.",H("☀️",fx="grow"),None),
 ("PROBLEM","Earth is flying sideways around the Sun at thirty kilometres a second, and so are you.",ST(30,' km/s','sideways speed',"🌍"),"space"),
 ("THE CATCH","To fall in, you have to cancel almost all of that speed. Otherwise you just keep missing.",H("🚀",fx="shake",tag="MISSED"),"space"),
 ("2018","NASA's Parker Solar Probe needed seven flybys of Venus just to get close.",ST(7,'','Venus flybys',"🛰️",frm=0),"space"),
 ("CLOSE UP","If you made it, the surface is about five thousand five hundred degrees. You'd vanish long before.",ST(5500,'°C','surface of the Sun',"🔥",hot=True),None),
 ("THE TWIST","The Sun is the easiest thing to see and the hardest to hit. So, what if you tried to fall into the Sun?",H("🎯",tag="HARD MODE"),None)])
J['trex']=S("What if a T. rex chased you? 🦖 #shorts","What if a *T. rex* chased *you?*","night",[
 ("0 SEC","A T. rex has spotted you and starts to run. Good news, you might actually be faster.",H("🦖",fx="shake",tag="RUN"),None),
 ("5 SEC","Studies of its bones suggest a T. rex topped out around twenty kilometres an hour.",ST(20,' km/h','T. rex top speed',"🦖",hot=True),None),
 ("10 SEC","A fit person can sprint about that fast. Usain Bolt hit over forty.",VS("🏃","You","🦖","T. rex",mid='≈'),"sky"),
 ("20 SEC","But don't stop. Its sense of smell was one of the best of any animal ever.",H("👃",side=["💨","👣"],tag="TRACKING"),None),
 ("30 SEC","And if it catches you, that bite could crush bone with over three tonnes of force.",H("🦷",fx="flash",tag="CHOMP"),"fire"),
 ("THE TWIST","So your best chance isn't hiding. It's cardio. So, what if a T. rex chased you?",H("🏃",tag="KEEP GOING"),None)])
J['ice']=S("What if all the ice on Earth melted? 🧊 #shorts","What if all the *ice* on Earth *melted?*","ice",[
 ("DAY 0","If every bit of ice on Earth melted, sea levels would rise around seventy metres. Say goodbye to London.",ST(70,' m','sea level rise',"🌊",hot=True),None),
 ("YEAR 1","Most of that water is locked in Antarctica. Its ice is up to four kilometres thick.",H("🧊",side=["🐧","🐧"],tag="4 KM THICK"),None),
 ("CENTURY 1","London, New York, Amsterdam, Shanghai. All underwater.",SW("🏙️","🌊","🗽","🌊","🏰","🌊"),"ocean"),
 ("MILLENNIA","Whole countries shrink. The coastline of every continent is redrawn.",H("🗺️",fx="shrink",tag="REDRAWN"),"ocean"),
 ("HOW LONG","The good news? Melting all of it would take thousands of years.",ST(5000,' yrs','to melt it all',"⏳"),"sky"),
 ("THE TWIST","But even a few metres would flood cities where hundreds of millions live. So, what if all the ice melted?",H("🏘️",fx="shake",tag="FLOODED"),"ocean")])
J['yellowstone']=S("What if Yellowstone erupted? 🌋 #shorts","What if *Yellowstone* erupted *tomorrow?*","fire",[
 ("HOUR 0","Under Yellowstone park sits a supervolcano. If it fully erupted, ash would fall in cities over a thousand kilometres away.",H("🌋",fx="flash",tag="SUPER"),None),
 ("HOUR 1","Its last super eruption was about six hundred and forty thousand years ago.",ST(640000,' yrs ago','last super eruption',"⏳"),"night"),
 ("DAY 1","Ash covers much of the United States, collapsing roofs and grounding planes.",H("🌫️",fx="shake",side=["🏠","✈️"]),None),
 ("YEAR 1","Ash in the sky cools the planet. Harvests fail around the world.",M("🌡️","Global temp",100,85),"ice"),
 ("THE ODDS","The odds of a super eruption in any year? Roughly one in seven hundred thousand.",ST(730000,'','1 in ... per year',"🎲",prefix='1 in '),"night"),
 ("THE TWIST","You're far more likely to be hit by lightning. So, what if Yellowstone erupted tomorrow?",H("⚡",fx="flash",tag="MORE LIKELY"),None)])
J['solarstorm']=S("What if a giant solar storm hit Earth today? 🌞 #shorts","What if a *solar storm* hit Earth *today?*","space",[
 ("1859","In 1859, a solar storm made telegraph wires spark and shock their operators. Today, it would hit something much bigger.",H("☀️",fx="flash",tag="1859"),"fire"),
 ("HOUR 0","A blast of charged particles from the Sun reaches Earth in about a day.",H("🌞",fx="grow",side=["💨","💨"]),"fire"),
 ("HOUR 1","Northern lights appear so far south people can read by them at night.",H("🌌",side=["✨","✨"],tag="AURORAS"),"night"),
 ("HOUR 2","Power grids overload. Transformers burn out. Whole regions go dark.",H("🔌",fx="shake",tag="BLACKOUT"),"night"),
 ("WEEK 1","Satellites, GPS and phones can fail. Repairs could take months.",H("🛰️",side=["📵","🗺️"],tag="OFFLINE"),None),
 ("THE TWIST","In 2012, a storm that size missed Earth by about nine days. So, what if a solar storm hit Earth today?",ST(9,' days','how close we came',"😬",hot=True),None)])
for k,v in J.items(): json.dump(v,open(f'/root/jobs2/{k}.json','w'),ensure_ascii=False,indent=1)
print(len(J))
