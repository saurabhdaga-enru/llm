# Content for "India & Me" activity books. One dict per state (28 states).
# hero = line icon to colour (2-5), hero_label; count = colour icon to count (2-5)
# animal_icon = line icon of the state animal (5-8)
# quiz = list of (question, [a,b,c], correct_index)
S = []
def st(**k): S.append(k)

st(name="Andhra Pradesh", cap="Amaravati", lang="Telugu", animal="Blackbuck", animal_icon="deer",
   bird="Rose-ringed parakeet", dance="Kuchipudi", food="Pesarattu (green moong dosa)", fest="Sankranti",
   sight="Tirumala Temple", hero="deer", hero_label="Blackbuck", count="hot-pepper", count_label="chillies",
   tiny="Andhra Pradesh grows lots of spicy red chillies!",
   fact="The town of Guntur grows so many chillies that it is called the chilli capital of India!",
   history="More than 2,000 years ago, Amaravati was a busy centre of learning with a giant Buddhist stupa. Its stone carvings were so beautiful that some are now kept in museums around the world. The famous Kuchipudi dance is named after a small village in this state.",
   quiz=[("Kuchipudi is a famous…",["dance","sweet","river"],0),
         ("Which crop is Guntur famous for?",["apples","chillies","tea"],1),
         ("What is the state animal?",["Blackbuck","Camel","Rhino"],0)],
   ws=["AMARAVATI","KUCHIPUDI","CHILLI","TELUGU","BLACKBUCK","SANKRANTI"])

st(name="Arunachal Pradesh", cap="Itanagar", lang="English, plus many tribal languages", animal="Mithun", animal_icon="bison",
   bird="Great hornbill", dance="Aji Lhamu", food="Thukpa (noodle soup)", fest="Losar & Solung",
   sight="Tawang Monastery", hero="bison", hero_label="Mithun", count="kiwi-fruit", count_label="kiwis",
   tiny="Arunachal Pradesh is the first place in India to see the sunrise!",
   fact="Its name means 'land of the dawn-lit mountains'. The sun rises here before anywhere else in India!",
   history="Tawang Monastery was built high in the mountains in the 1680s. It is the largest monastery in India, and hundreds of monks live and study there. Arunachal has more than 25 major tribes, each with its own festivals, clothes and stories.",
   quiz=[("Arunachal Pradesh means land of the…",["desert sands","dawn-lit mountains","seven rivers"],1),
         ("Which fruit does Arunachal grow a lot of?",["Kiwi","Coconut","Date"],0),
         ("The Great hornbill is the state…",["animal","flower","bird"],2)],
   ws=["ITANAGAR","TAWANG","MITHUN","HORNBILL","THUKPA","SUNRISE"])

st(name="Assam", cap="Dispur", lang="Assamese", animal="One-horned rhinoceros", animal_icon="rhinoceros",
   bird="White-winged wood duck", dance="Bihu", food="Masor tenga (tangy fish curry)", fest="Bihu",
   sight="Kaziranga National Park", hero="rhinoceros", hero_label="Rhino", count="teacup-without-handle", count_label="cups of tea",
   tiny="Assam is home to the big one-horned rhino!",
   fact="Kaziranga National Park is home to most of the world's one-horned rhinos!",
   history="The Ahom kings ruled Assam for about 600 years. In 1671 the brave general Lachit Borphukan defeated a much bigger Mughal army in the Battle of Saraighat on the Brahmaputra river. Today Assam is one of the biggest tea-growing places in the world.",
   quiz=[("Which animal is Kaziranga famous for?",["Lion","One-horned rhino","Camel"],1),
         ("Which big river flows through Assam?",["Brahmaputra","Narmada","Kaveri"],0),
         ("Bihu is a…",["festival and dance","mountain","type of tea"],0)],
   ws=["DISPUR","RHINO","BIHU","TEA","KAZIRANGA","AHOM"])

st(name="Bihar", cap="Patna", lang="Hindi (also Bhojpuri, Maithili, Magahi)", animal="Gaur (Indian bison)", animal_icon="bison",
   bird="House sparrow", dance="Jat-Jatin", food="Litti chokha", fest="Chhath Puja",
   sight="Mahabodhi Temple, Bodh Gaya", hero="sun", hero_label="Sun", count="sun", count_label="suns",
   tiny="In Bihar, people pray to the Sun during Chhath Puja!",
   fact="Nalanda in Bihar was one of the oldest universities in the world. Students came from far-away lands to study here!",
   history="Long ago, Patna was called Pataliputra, the capital of the mighty Mauryan Empire. Emperor Ashoka ruled from here. The Buddha found enlightenment under a Bodhi tree at Bodh Gaya, and the ancient Nalanda university had a library with thousands of books.",
   quiz=[("What was Patna called long ago?",["Pataliputra","Indraprastha","Kashi"],0),
         ("Where did the Buddha find enlightenment?",["Bodh Gaya","Goa","Shimla"],0),
         ("Litti chokha is a…",["dance","food","festival"],1)],
   ws=["PATNA","NALANDA","CHHATH","LITTI","ASHOKA","SPARROW"])

st(name="Chhattisgarh", cap="Raipur", lang="Hindi, Chhattisgarhi", animal="Wild water buffalo", animal_icon="water-buffalo",
   bird="Hill myna", dance="Panthi", food="Chila (rice pancake)", fest="Bastar Dussehra",
   sight="Chitrakote Falls", hero="water-buffalo", hero_label="Water buffalo", count="sheaf-of-rice", count_label="bunches of rice",
   tiny="Chhattisgarh grows so much rice!",
   fact="Chhattisgarh is called the 'rice bowl of India', and its Bastar Dussehra festival lasts about 75 days!",
   history="Chhattisgarh's name means 'thirty-six forts'. At Sirpur, people built temples and monasteries more than 1,300 years ago. The Laxman Temple there is made of carved bricks. Many tribal communities live in its thick forests.",
   quiz=[("Chhattisgarh is called the rice bowl of…",["India","Asia","Africa"],0),
         ("How long does Bastar Dussehra last?",["1 day","About 75 days","1 week"],1),
         ("Chitrakote is a famous…",["waterfall","fort","beach"],0)],
   ws=["RAIPUR","RICE","BASTAR","PANTHI","BUFFALO","CHILA"])

st(name="Goa", cap="Panaji", lang="Konkani", animal="Gaur (Indian bison)", animal_icon="bison",
   bird="Flame-throated bulbul", dance="Fugdi", food="Fish curry rice", fest="Goa Carnival",
   sight="Basilica of Bom Jesus", hero="fish", hero_label="Fish", count="spiral-shell", count_label="shells",
   tiny="Goa has sunny beaches and yummy fish curry!",
   fact="Goa is India's smallest state, but it has more than 100 km of coastline full of sandy beaches!",
   history="Portuguese traders arrived in Goa in 1510 and ruled it for about 450 years, until Goa became part of India in 1961. That is why you can still see old churches, colourful houses and Portuguese words in Goa today.",
   quiz=[("Goa is India's ___ state by area.",["biggest","smallest","coldest"],1),
         ("Who ruled Goa for about 450 years?",["The Portuguese","The Mughals","The Cholas"],0),
         ("What do people in Goa love to eat?",["Fish curry rice","Dal baati","Momos"],0)],
   ws=["PANAJI","BEACH","KONKANI","FUGDI","CARNIVAL","FISH"])

st(name="Gujarat", cap="Gandhinagar", lang="Gujarati", animal="Asiatic lion", animal_icon="lion",
   bird="Greater flamingo", dance="Garba", food="Dhokla", fest="Uttarayan (kite festival)",
   sight="Statue of Unity", hero="lion", hero_label="Lion", count="kite", count_label="kites",
   tiny="In Gujarat, the sky fills with kites at Uttarayan!",
   fact="The Gir forest in Gujarat is the only place in the world where Asiatic lions live in the wild!",
   history="About 4,500 years ago, people of the Harappan civilisation built the port town of Lothal here, with one of the oldest dockyards in the world. Mahatma Gandhi was born in Porbandar, Gujarat. The Statue of Unity, of Sardar Vallabhbhai Patel, is the tallest statue in the world.",
   quiz=[("Where do Asiatic lions live in the wild?",["Gir forest","Sundarbans","Kaziranga"],0),
         ("Garba is a…",["sweet","dance","boat"],1),
         ("Which leader was born in Porbandar?",["Mahatma Gandhi","Ashoka","Shivaji"],0)],
   ws=["GARBA","DHOKLA","LION","GIR","KITE","LOTHAL"])

st(name="Haryana", cap="Chandigarh", lang="Hindi", animal="Blackbuck", animal_icon="deer",
   bird="Black francolin", dance="Phag", food="Bajra roti with white butter", fest="Teej",
   sight="Kurukshetra", hero="cow", hero_label="Cow", count="glass-of-milk", count_label="glasses of milk",
   tiny="Haryana loves fresh milk, lassi and butter!",
   fact="Haryana shares its capital city, Chandigarh, with Punjab!",
   history="Kurukshetra is where the great battle of the Mahabharata is set, and where Krishna is said to have spoken the Bhagavad Gita. Three famous battles were fought at Panipat. The first one, in 1526, began the Mughal Empire.",
   quiz=[("Which state shares Chandigarh with Haryana?",["Punjab","Bihar","Goa"],0),
         ("Which famous story is set at Kurukshetra?",["Mahabharata","Panchatantra","Jungle Book"],0),
         ("Teej is a…",["festival","mountain","sweet"],0)],
   ws=["PANIPAT","MILK","TEEJ","PHAG","BAJRA","GITA"])

st(name="Himachal Pradesh", cap="Shimla", lang="Hindi", animal="Snow leopard", animal_icon="leopard",
   bird="Western tragopan", dance="Nati", food="Siddu (steamed bread)", fest="Kullu Dussehra",
   sight="Kalka–Shimla toy train", hero="leopard", hero_label="Snow leopard", count="red-apple", count_label="apples",
   tiny="Himachal has snowy mountains and crunchy apples!",
   fact="The little toy train from Kalka to Shimla goes through more than 100 tunnels!",
   history="The British made Shimla their 'summer capital' because it stayed cool in the hot months. The Kalka–Shimla railway, opened in 1903, is now a UNESCO World Heritage Site. Himachal is also home to Dharamshala, where the Dalai Lama lives.",
   quiz=[("Which fruit is Himachal famous for?",["Apples","Coconuts","Pineapples"],0),
         ("The state animal is the…",["snow leopard","camel","rhino"],0),
         ("Shimla was the British summer…",["capital","beach","festival"],0)],
   ws=["SHIMLA","APPLE","NATI","KULLU","SNOW","SIDDU"])

st(name="Jharkhand", cap="Ranchi", lang="Hindi", animal="Elephant", animal_icon="elephant",
   bird="Asian koel", dance="Chhau", food="Dhuska", fest="Sarhul",
   sight="Hundru Falls", hero="elephant", hero_label="Elephant", count="evergreen-tree", count_label="trees",
   tiny="Jharkhand means 'land of forests'!",
   fact="Jharkhand has huge amounts of coal and iron, and lots of waterfalls!",
   history="Birsa Munda, a brave tribal leader, fought for the rights of his people against British rule. Jharkhand became a state on his birthday, 15 November, in the year 2000. During Sarhul, people celebrate the new flowers of the sal tree.",
   quiz=[("Jharkhand means land of…",["forests","rivers","deserts"],0),
         ("Which brave leader was born in Jharkhand?",["Birsa Munda","Shivaji","Ranjit Singh"],0),
         ("Sarhul celebrates…",["sal tree flowers","snow","kites"],0)],
   ws=["RANCHI","BIRSA","SARHUL","FOREST","CHHAU","DHUSKA"])

st(name="Karnataka", cap="Bengaluru", lang="Kannada", animal="Elephant", animal_icon="elephant",
   bird="Indian roller", dance="Yakshagana", food="Bisi bele bath", fest="Mysuru Dasara",
   sight="Hampi", hero="elephant", hero_label="Dasara elephant", count="hot-beverage", count_label="cups of coffee",
   tiny="Decorated elephants walk in the Mysuru Dasara parade!",
   fact="Mysuru Palace is lit up with nearly 100,000 light bulbs on festival nights!",
   history="Hampi was the capital of the rich Vijayanagara Empire about 500 years ago. Visitors from far away wrote that it was one of the biggest cities in the world. Later, Tipu Sultan of Mysuru used iron rockets in battle. Today Bengaluru is India's tech city.",
   quiz=[("Hampi was the capital of which empire?",["Vijayanagara","Mauryan","Ahom"],0),
         ("Which drink does Karnataka grow most of in India?",["Coffee","Tea","Coconut water"],0),
         ("Yakshagana is a…",["dance-drama","fort","sweet"],0)],
   ws=["HAMPI","MYSURU","COFFEE","KANNADA","DASARA","TIPU"])

st(name="Kerala", cap="Thiruvananthapuram", lang="Malayalam", animal="Elephant", animal_icon="elephant",
   bird="Great hornbill", dance="Kathakali", food="Sadya (feast on a banana leaf)", fest="Onam",
   sight="Backwaters of Alappuzha", hero="coconut", hero_label="Coconut", count="banana", count_label="bananas",
   tiny="Kerala is full of coconut trees!",
   fact="During Onam, long snake boats with over 100 rowers race on the rivers!",
   history="For thousands of years, traders from Rome, Arabia and China sailed to Kerala for its pepper and spices. In 1498 Vasco da Gama landed near Kozhikode, opening the sea route from Europe to India. Kerala today has one of the highest literacy rates in India.",
   quiz=[("Kerala's spices attracted traders from…",["far-away lands","only Delhi","the moon"],0),
         ("Onam is famous for…",["snake boat races","kite flying","camel fairs"],0),
         ("Kathakali dancers wear…",["colourful face makeup","snow boots","helmets"],0)],
   ws=["ONAM","KATHAKALI","SADYA","COCONUT","PEPPER","BOAT"])

st(name="Madhya Pradesh", cap="Bhopal", lang="Hindi", animal="Barasingha (swamp deer)", animal_icon="deer",
   bird="Indian paradise flycatcher", dance="Matki", food="Poha and jalebi", fest="Khajuraho Dance Festival",
   sight="Sanchi Stupa", hero="tiger", hero_label="Tiger", count="paw-prints", count_label="paw prints",
   tiny="Madhya Pradesh has the most tigers in India!",
   fact="Madhya Pradesh is called the 'Heart of India' and has more tigers than any other state!",
   history="The rock shelters of Bhimbetka have paintings made by people thousands of years ago. Emperor Ashoka built the great stupa at Sanchi over 2,200 years ago, and the Khajuraho temples are covered in amazing stone carvings.",
   quiz=[("MP is called the ___ of India.",["Heart","Crown","Gate"],0),
         ("Which animal is MP famous for?",["Tiger","Camel","Penguin"],0),
         ("Who built the Sanchi Stupa?",["Ashoka","Akbar","Tipu Sultan"],0)],
   ws=["BHOPAL","TIGER","SANCHI","POHA","KHAJURAHO","HEART"])

st(name="Maharashtra", cap="Mumbai", lang="Marathi", animal="Indian giant squirrel", animal_icon="chipmunk",
   bird="Yellow-footed green pigeon", dance="Lavani", food="Vada pav", fest="Ganesh Chaturthi",
   sight="Ajanta & Ellora Caves", hero="chipmunk", hero_label="Giant squirrel", count="mango", count_label="Alphonso mangoes",
   tiny="Maharashtra loves Ganpati Bappa and vada pav!",
   fact="Mumbai is the home of Bollywood, where hundreds of Hindi films are made every year!",
   history="Chhatrapati Shivaji Maharaj founded the Maratha kingdom in the 1600s. He built strong hill forts and even sea forts, and started a navy. The Ajanta caves have beautiful paintings that are over 1,500 years old.",
   quiz=[("Who founded the Maratha kingdom?",["Shivaji Maharaj","Ashoka","Babur"],0),
         ("Vada pav is a…",["snack","dance","boat"],0),
         ("Ajanta is famous for its…",["cave paintings","tea gardens","deserts"],0)],
   ws=["MUMBAI","SHIVAJI","LAVANI","GANESH","AJANTA","VADAPAV"])

st(name="Manipur", cap="Imphal", lang="Manipuri (Meiteilon)", animal="Sangai deer", animal_icon="deer",
   bird="Mrs Hume's pheasant", dance="Manipuri Raas Leela", food="Chak-hao kheer (black rice pudding)", fest="Yaoshang",
   sight="Loktak Lake", hero="deer", hero_label="Sangai deer", count="lotus", count_label="lotus flowers",
   tiny="Manipur has a lake with floating islands!",
   fact="Loktak Lake has floating islands called phumdis, and the world's only floating national park!",
   history="The modern game of polo grew from Sagol Kangjei, a horse game played in Manipur for centuries. British soldiers learned it here and spread it around the world. In 1944, a major battle of World War II was fought at Imphal.",
   quiz=[("Which sport came from Manipur?",["Polo","Cricket","Chess"],0),
         ("The floating islands are called…",["phumdis","ghats","dunes"],0),
         ("Manipur's state animal is the…",["Sangai deer","Camel","Lion"],0)],
   ws=["IMPHAL","LOKTAK","POLO","SANGAI","PHUMDI","YAOSHANG"])

st(name="Meghalaya", cap="Shillong", lang="Khasi, Garo, English", animal="Clouded leopard", animal_icon="leopard",
   bird="Hill myna", dance="Wangala", food="Jadoh (rice dish)", fest="Wangala",
   sight="Living root bridges", hero="cloud-with-rain", hero_label="Rain cloud", count="umbrella-with-rain-drops", count_label="umbrellas",
   tiny="Meghalaya means 'abode of the clouds'. It rains a lot!",
   fact="Mawsynram in Meghalaya is one of the wettest places on Earth!",
   history="For hundreds of years, the Khasi people have grown 'living root bridges' by guiding the roots of rubber fig trees across rivers. Some bridges are over 100 years old and still get stronger every year. Among the Khasi and Garo, children take their mother's family name.",
   quiz=[("Meghalaya means abode of the…",["clouds","lions","kings"],0),
         ("The root bridges are made from…",["living tree roots","steel","plastic"],0),
         ("Mawsynram is one of the ___ places on Earth.",["wettest","hottest","flattest"],0)],
   ws=["SHILLONG","CLOUD","RAIN","KHASI","WANGALA","ROOTS"])

st(name="Mizoram", cap="Aizawl", lang="Mizo", animal="Serow", animal_icon="goat",
   bird="Mrs Hume's pheasant", dance="Cheraw (bamboo dance)", food="Bai (vegetable stew)", fest="Chapchar Kut",
   sight="Vantawng Falls", hero="goat", hero_label="Serow", count="musical-note", count_label="musical notes",
   tiny="In Mizoram, people dance between clapping bamboo poles!",
   fact="In the Cheraw dance, dancers hop between bamboo poles that clap together, without getting their feet caught!",
   history="Mizoram means 'land of the hill people'. Its hills are covered with bamboo forests. Chapchar Kut is a spring festival held after the forest is cleared for farming. Mizoram has one of the highest literacy rates in India.",
   quiz=[("Mizoram means land of the…",["hill people","sea people","desert people"],0),
         ("Cheraw is danced with…",["bamboo poles","swords","kites"],0),
         ("Chapchar Kut is a ___ festival.",["spring","snow","kite"],0)],
   ws=["AIZAWL","CHERAW","BAMBOO","MIZO","SEROW","KUT"])

st(name="Nagaland", cap="Kohima", lang="English, Nagamese", animal="Mithun", animal_icon="bison",
   bird="Blyth's tragopan", dance="Naga warrior dances", food="Smoked pork with bamboo shoot", fest="Hornbill Festival",
   sight="Dzükou Valley", hero="hot-pepper", hero_label="King chilli", count="drum", count_label="drums",
   tiny="Nagaland grows one of the hottest chillies in the world!",
   fact="The Raja Mircha (king chilli) from Nagaland is one of the hottest chillies on the planet!",
   history="Nagaland is home to many Naga tribes, each with its own language, dress and dances. In 1944, the Battle of Kohima was one of the turning points of World War II in Asia. Every December, all the tribes celebrate together at the Hornbill Festival.",
   quiz=[("When is the Hornbill Festival held?",["December","June","March"],0),
         ("Raja Mircha is a very hot…",["chilli","sun","river"],0),
         ("Nagaland is home to many…",["tribes","deserts","volcanoes"],0)],
   ws=["KOHIMA","HORNBILL","NAGA","CHILLI","MITHUN","DZUKOU"])

st(name="Odisha", cap="Bhubaneswar", lang="Odia", animal="Sambar deer", animal_icon="deer",
   bird="Indian roller", dance="Odissi", food="Pakhala (rice in water)", fest="Rath Yatra",
   sight="Konark Sun Temple", hero="turtle", hero_label="Olive ridley turtle", count="wheel", count_label="wheels",
   tiny="Lots of baby turtles hatch on Odisha's beaches!",
   fact="Every year, thousands of olive ridley sea turtles come to Odisha's beaches to lay their eggs!",
   history="Around 261 BCE, Emperor Ashoka fought the terrible Kalinga war here. He was so sad about the war that he gave up fighting and spread peace. The Konark Sun Temple is built like a giant chariot with 24 carved stone wheels.",
   quiz=[("Which war changed Emperor Ashoka?",["Kalinga war","Panipat","Kohima"],0),
         ("The Konark temple looks like a giant…",["chariot","ship","tree"],0),
         ("Rath Yatra is a famous…",["chariot festival","kite festival","boat race"],0)],
   ws=["ODISSI","KONARK","KALINGA","TURTLE","RATH","PAKHALA"])

st(name="Punjab", cap="Chandigarh", lang="Punjabi", animal="Blackbuck", animal_icon="deer",
   bird="Northern goshawk (Baaz)", dance="Bhangra", food="Sarson da saag & makki di roti", fest="Baisakhi",
   sight="Golden Temple, Amritsar", hero="tractor", hero_label="Tractor", count="stuffed-flatbread", count_label="parathas",
   tiny="Punjab has big green fields and happy Bhangra dancing!",
   fact="The Golden Temple's kitchen (langar) serves free meals to as many as 100,000 people a day!",
   history="Maharaja Ranjit Singh built a strong Sikh Empire in the early 1800s. In 1919, many peaceful people were killed at Jallianwala Bagh in Amritsar, which made the freedom struggle even stronger. Punjab's farms grow so much wheat that it is called the 'granary of India'.",
   quiz=[("The Golden Temple is in…",["Amritsar","Patna","Kochi"],0),
         ("Bhangra is a lively…",["dance","sweet","river"],0),
         ("Punjab is called the ___ of India.",["granary","tea garden","desert"],0)],
   ws=["BHANGRA","AMRITSAR","WHEAT","LANGAR","LOHRI","BAISAKHI"])

st(name="Rajasthan", cap="Jaipur", lang="Hindi, Rajasthani", animal="Camel (and Chinkara)", animal_icon="camel",
   bird="Great Indian bustard", dance="Ghoomar", food="Dal baati churma", fest="Pushkar Fair",
   sight="Hawa Mahal, Jaipur", hero="camel", hero_label="Camel", count="crown", count_label="crowns",
   tiny="Camels walk across the sandy Thar desert in Rajasthan!",
   fact="Jaipur is called the 'Pink City', and the Hawa Mahal has 953 little windows!",
   history="Rajasthan means 'land of kings'. Rajput rulers built huge forts like Chittorgarh and Mehrangarh. Maharana Pratap of Mewar is remembered for his courage. At the Pushkar Fair, thousands of camels gather every year.",
   quiz=[("Jaipur is called the ___ City.",["Pink","Blue","Golden"],0),
         ("Rajasthan means land of…",["kings","clouds","rivers"],0),
         ("Which desert is in Rajasthan?",["Thar","Sahara","Gobi"],0)],
   ws=["JAIPUR","CAMEL","THAR","GHOOMAR","FORT","PUSHKAR"])

st(name="Sikkim", cap="Gangtok", lang="Nepali, Sikkimese, Lepcha", animal="Red panda", animal_icon="snow-capped-mountain",
   bird="Blood pheasant", dance="Singhi Chham (snow lion dance)", food="Momos", fest="Losoong",
   sight="Kanchenjunga mountain", hero="dumpling", hero_label="Momo", count="tangerine", count_label="oranges",
   tiny="Sikkim has tall snowy mountains and yummy momos!",
   fact="Sikkim was the first state in India where all farming is organic, with no chemical sprays!",
   history="For more than 300 years, Sikkim was a small kingdom ruled by kings called Chogyals. It became a state of India in 1975. Kanchenjunga, the third-highest mountain in the world, is worshipped as Sikkim's guardian.",
   quiz=[("Which is the state animal of Sikkim?",["Red panda","Camel","Lion"],0),
         ("Kanchenjunga is a…",["mountain","lake","temple"],0),
         ("Sikkim's farming is fully…",["organic","underwater","on boats"],0)],
   ws=["GANGTOK","MOMO","PANDA","ORGANIC","CHOGYAL","LOSOONG"])

st(name="Tamil Nadu", cap="Chennai", lang="Tamil", animal="Nilgiri tahr", animal_icon="goat",
   bird="Emerald dove", dance="Bharatanatyam", food="Idli and dosa", fest="Pongal",
   sight="Brihadeeswarar Temple, Thanjavur", hero="hindu-temple", hero_label="Temple", count="blossom", count_label="jasmine flowers",
   tiny="Tamil Nadu has tall temples and soft idlis!",
   fact="Tamil is one of the oldest languages in the world that people still speak every day!",
   history="The Chola kings had a powerful navy that sailed as far as Southeast Asia. King Rajaraja Chola built the giant Brihadeeswarar Temple in Thanjavur over 1,000 years ago. At Pongal, families cook sweet rice in new pots until it boils over, for good luck!",
   quiz=[("Which kings built the Thanjavur temple?",["Cholas","Mughals","Ahoms"],0),
         ("Bharatanatyam is a…",["classical dance","fort","snack"],0),
         ("At Pongal, people cook…",["sweet rice","pizza","momos"],0)],
   ws=["CHENNAI","PONGAL","IDLI","DOSA","CHOLA","TAMIL"])

st(name="Telangana", cap="Hyderabad", lang="Telugu, Urdu", animal="Chital (spotted deer)", animal_icon="deer",
   bird="Indian roller", dance="Perini Sivatandavam", food="Hyderabadi biryani", fest="Bathukamma",
   sight="Charminar", hero="deer", hero_label="Spotted deer", count="gem-stone", count_label="diamonds",
   tiny="Telangana is famous for the Charminar and yummy biryani!",
   fact="Golconda, near Hyderabad, was once the world's most famous diamond market. The Koh-i-Noor was traded there!",
   history="Sultan Muhammad Quli Qutb Shah built the Charminar, with its four tall minarets, in 1591. Golconda Fort was a great diamond-trading centre. Telangana became India's newest state in 2014. During Bathukamma, women stack flowers into colourful towers.",
   quiz=[("Charminar has how many minarets?",["Four","Two","Ten"],0),
         ("Golconda was once a famous market for…",["diamonds","camels","tea"],0),
         ("Bathukamma is a festival of…",["flowers","kites","snow"],0)],
   ws=["CHARMINAR","BIRYANI","GOLCONDA","DIAMOND","PERINI","HYDERABAD"])

st(name="Tripura", cap="Agartala", lang="Bengali, Kokborok", animal="Phayre's leaf monkey", animal_icon="monkey",
   bird="Green imperial pigeon", dance="Hojagiri", food="Mui borok (with berma)", fest="Kharchi Puja",
   sight="Neermahal water palace", hero="monkey", hero_label="Leaf monkey", count="pineapple", count_label="pineapples",
   tiny="Tripura grows sweet, juicy pineapples!",
   fact="In the Hojagiri dance, dancers balance pots and lamps on their heads while moving!",
   history="Tripura was ruled for hundreds of years by the Manikya kings. Maharaja Bir Bikram built Neermahal, a beautiful palace in the middle of Rudrasagar Lake. Tripura's 'Queen' pineapple is famous for its sweet taste.",
   quiz=[("Neermahal is a palace in a…",["lake","desert","forest"],0),
         ("Hojagiri dancers balance…",["pots on their heads","books","bicycles"],0),
         ("Which fruit is Tripura famous for?",["Pineapple","Apple","Date"],0)],
   ws=["AGARTALA","HOJAGIRI","PINEAPPLE","PALACE","MANIKYA","MONKEY"])

st(name="Uttar Pradesh", cap="Lucknow", lang="Hindi, Urdu", animal="Barasingha (swamp deer)", animal_icon="deer",
   bird="Sarus crane", dance="Kathak", food="Petha & Lucknowi kebabs", fest="Kumbh Mela",
   sight="Taj Mahal, Agra", hero="mango", hero_label="Mango", count="diya-lamp", count_label="diyas",
   tiny="Uttar Pradesh is home to the beautiful Taj Mahal!",
   fact="The Kumbh Mela at Prayagraj is one of the biggest gatherings of people on Earth. Millions of people come!",
   history="Mughal emperor Shah Jahan built the Taj Mahal in Agra in memory of his wife Mumtaz Mahal; it took about 20 years. Varanasi, on the river Ganga, is one of the oldest living cities in the world. The Kathak dance tells stories with spins and footwork.",
   quiz=[("Who built the Taj Mahal?",["Shah Jahan","Ashoka","Shivaji"],0),
         ("Varanasi is on the banks of the…",["Ganga","Kaveri","Brahmaputra"],0),
         ("The state bird is the…",["Sarus crane","Peacock","Flamingo"],0)],
   ws=["LUCKNOW","TAJMAHAL","KATHAK","AGRA","GANGA","KUMBH"])

st(name="Uttarakhand", cap="Dehradun", lang="Hindi, Garhwali, Kumaoni", animal="Alpine musk deer", animal_icon="deer",
   bird="Himalayan monal", dance="Choliya", food="Kafuli (spinach curry)", fest="Phool Dei",
   sight="Valley of Flowers", hero="snow-capped-mountain", hero_label="Himalayas", count="snowflake", count_label="snowflakes",
   tiny="The river Ganga begins high up in Uttarakhand's mountains!",
   fact="The holy river Ganga begins at the Gangotri glacier in Uttarakhand!",
   history="In 1973, villagers in Uttarakhand, many of them women, hugged trees to stop them from being cut down. This was the Chipko movement. 'Chipko' means 'to hug'. The Valley of Flowers bursts with hundreds of kinds of wildflowers every summer.",
   quiz=[("Chipko means…",["to hug","to run","to sing"],0),
         ("Which river begins at Gangotri?",["Ganga","Narmada","Godavari"],0),
         ("The Himalayan monal is a colourful…",["bird","fish","flower"],0)],
   ws=["DEHRADUN","CHIPKO","GANGA","MONAL","GLACIER","FLOWERS"])

st(name="West Bengal", cap="Kolkata", lang="Bengali", animal="Fishing cat", animal_icon="cat",
   bird="White-throated kingfisher", dance="Gaudiya Nritya", food="Rosogolla & machher jhol (fish curry)", fest="Durga Puja",
   sight="Sundarbans & Victoria Memorial", hero="cat", hero_label="Fishing cat", count="fish", count_label="fish",
   tiny="In West Bengal, the fishing cat loves to swim and catch fish!",
   fact="The Sundarbans is the largest mangrove forest in the world, and its tigers can swim!",
   history="Kolkata was the capital of British India until 1911. Rabindranath Tagore from Bengal became the first Asian to win the Nobel Prize, in 1913, and he wrote India's national anthem. Kolkata's Durga Puja is on UNESCO's list of world heritage celebrations.",
   quiz=[("Who wrote India's national anthem?",["Rabindranath Tagore","Ashoka","Gandhi"],0),
         ("The Sundarbans is a ___ forest.",["mangrove","pine","desert"],0),
         ("Rosogolla is a…",["sweet","dance","boat"],0)],
   ws=["KOLKATA","TAGORE","DURGA","ROSOGOLLA","TIGER","SUNDARBAN"])

PALETTE = ["#F9C784","#A8DADC","#CDB4DB","#B9E4C9","#FFAFCC","#BDE0FE","#FFD6A5","#CAFFBF","#E4C1F9","#FDFFB6"]
