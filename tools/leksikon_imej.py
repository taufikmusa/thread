"""Leksikon visual untuk tools/jana_imej.py.

Setiap entri: (slug, regex_kata_Melayu, prop, scene, jenis)
  prop  = 'warna|kata nama' (warna boleh kosong) atau None. Ayat prop dibina oleh penjana.
  scene = frasa latar bahasa Inggeris (tanpa titik, tanpa orang/haiwan/teks/jenama) atau None.
  jenis = 'o' (luar, cahaya ikut masa), 'i' (dalam), 'f' (cahaya sudah ditetapkan).
"""

L = []


def E(slug, stems, prop, scene, jenis='o'):
    L.append((slug, stems, prop, scene, jenis))


# ---------- pengangkutan ----------
E('kereta', r'kereta(?!\s+api)|memandu|pemandu', 'white|family sedan car', 'A quiet residential street in Malaysia with a few parked cars and neat gates')
E('pesawat', r'kapal terbang|pesawat|lapangan terbang|penerbangan|jet\b', 'white|passenger airplane', 'A wide airport apron with an empty runway and a few parked aircraft far away under a big open sky')
E('tren', r'\btren\b|kereta api|landasan|\blrt\b|\bmrt\b|komuter|stesen', 'silver|modern commuter train', 'Modern elevated light-rail train station platform in Malaysia, empty platform, tracks, no signs or brand names')
E('bas', r'\bbas\b|perhentian bas', 'yellow|city bus', 'An empty bus stop shelter beside a city road with a bench and a lamp post')
E('basikal', r'basikal|berbasikal', 'red|bicycle', 'A quiet park cycling path lined with tall rain trees')
E('motosikal', r'motosikal|skuter|\bhelmet\b', 'small|scooter', 'A narrow back lane in a Malaysian town with a parked scooter beside a shuttered shop')
E('ambulans', r'ambulans', 'white|ambulance with a red stripe and no text', 'A hospital driveway at night with a flashing red light reflecting on the wet road')
E('kapal', r'kapal(?!\s+terbang)|pelayaran|pelabuhan|\bferi\b', 'small|cargo ship', 'A calm harbour at dawn with moored ships and a misty horizon')
E('tayar', r'tayar|\broda\b', 'black|car tyre', 'A car workshop floor with a neat stack of tyres and a hydraulic lift', 'i')
E('jalan', r'jalan raya|lebuh|lebuhraya|bonggol|garisan|persimpangan|\bjalan\b', 'orange|traffic cone', 'A wide empty Malaysian highway with painted lane lines stretching toward the horizon')
E('lampu_isyarat', r'lampu isyarat|lampu trafik', '|traffic light showing a red light', 'A city crossroads with a traffic light glowing red and empty pedestrian crossing stripes')
E('keledar', r'tali pinggang keledar|keledar', 'black|car seat belt buckle', 'The empty interior of a parked car with the dashboard glowing softly', 'f')
E('kereta_dalam', r'cermin kereta|wiper|pengelap|dashboard|stereng', 'black|car steering wheel', 'The empty front seats of a parked car seen through a rain-streaked windshield', 'f')
E('minyak', r'\bminyak\b|petrol|\bpam\b', 'red|fuel pump nozzle', 'A petrol station forecourt at dusk with empty pumps and no signs or brand names')

# ---------- rumah & perabot ----------
E('rumah', r'\brumah\b|perumahan|kediaman|teres', None, 'A Malaysian terrace house street with neat porches and potted plants', 'o')
E('ruang_tamu', r'ruang tamu|\bsofa\b|televisyen|\btv\b', 'grey|sofa', 'A cozy modern living room with a soft sofa and a large window', 'i')
E('bilik_tidur', r'bilik tidur|\bkatil\b|tilam|bantal|\btidur\b|mengantuk|bermimpi|mimpi', 'white|pillow', 'A quiet bedroom with an unmade bed and a bedside lamp', 'i')
E('dapur', r'dapur|periuk|kuali|memasak|\bmasak\b|ketuhar|dibakar|\bbakar\b', 'steel|cooking pot with a lid', 'A tidy home kitchen counter with a rice cooker, a few plates and a steaming pot', 'i')
E('periuk_nasi', r'periuk nasi|rice cooker', 'white|electric rice cooker', 'A kitchen counter with an electric rice cooker beside a bowl of rice', 'i')
E('tandas', r'tandas|\bwc\b|singki|\bpaip\b|\bmandi\b', 'white|ceramic toilet bowl', 'A clean tiled bathroom with a basin and a chrome tap', 'i')
E('pintu', r'\bpintu\b|tombol|engsel|mangga|\bkunci\b', 'brass|door key', 'A closed wooden front door with a small porch light on', 'o')
E('tingkap', r'tingkap|langsir|\bcermin\b', 'rectangular|wall mirror', 'A large window with sheer curtains and soft light falling across the floor', 'i')
E('tangga', r'tangga|eskalator|\blif\b', 'wooden|ladder', 'A long indoor staircase with a polished handrail', 'i')
E('lantai', r'lantai|karpet|seramik|jubin|permaidani', 'red|rolled carpet', 'A polished tiled floor with a soft patch of window light', 'i')
E('dinding', r'dinding|\bdicat\b', 'white|paint roller', 'A plain painted wall with a soft shadow of a window frame', 'i')
E('perabot', r'perabot|almari|\brak\b|kabinet|laci', 'wooden|chair', 'A furniture showroom corner with a wooden cabinet and a chair', 'i')
E('meja', r'\bmeja\b|kerusi|bangku', 'wooden|desk lamp', 'A tidy wooden desk with a notebook, a pen and a cup of coffee, no writing visible', 'i')
E('lampu', r'lampu|mentol|cahaya|lilin|terang|gelap', 'glowing|light bulb', 'A dim room lit by a single warm lamp casting a soft pool of light', 'i')
E('kipas', r'kipas|penghawa|aircond|pendingin|\bangin\b', 'white|standing fan', 'A room with a ceiling fan turning slowly and curtains moving gently', 'i')
E('peti_sejuk', r'peti sejuk|\bfridge\b|\bbeku\b|freezer', 'white|refrigerator', 'A kitchen with a large refrigerator and a quiet morning glow', 'i')
E('mesin_basuh', r'mesin basuh|dobi|cucian|sabun', 'white|washing machine', 'A small laundry corner with a washing machine and a clothes rack', 'i')
E('baju', r'\bbaju\b|fesyen|kemeja|tali leher|seluar|pakaian', 'blue|folded shirt', 'A neat wardrobe with hangers and folded clothes in soft light', 'i')
E('kasut', r'kasut|selipar|tali kasut', 'black|leather shoe', 'A tidy shoe rack by a front door with a doormat', 'i')
E('payung', r'payung', 'open|umbrella', 'A rainy city street with wet pavement and puddles reflecting grey light')
E('beg', r'\bbeg\b|bagasi', 'brown|leather backpack', 'A luggage storage corner with a few bags stacked against a wall', 'i')
E('dompet', r'dompet|\bpoket\b', 'brown|leather wallet', 'A wooden table with an empty wallet and a few loose coins', 'i')

# ---------- makanan & minuman ----------
E('nasi', r'\bnasi\b|beras|bubur', 'white|bowl of steaming rice', 'A kitchen table with a bowl of steaming rice and a wooden spoon', 'i')
E('roti', r'\broti\b|\bkek\b|pizza|burger|donut', 'golden|loaf of bread', 'A bakery counter with golden loaves of bread in warm light', 'i')
E('kopi', r'\bkopi\b|\bteh\b|kafe|coffee', 'white|coffee cup with steam', 'A mamak restaurant table with a glass of teh tarik and plastic chairs, empty and quiet', 'i')
E('susu', r'\bsusu\b|\bkrim\b|mentega|\bkeju\b', 'glass|bottle of milk', 'A kitchen counter with a glass bottle of milk and morning light', 'i')
E('telur', r'telur', 'brown|egg', 'A kitchen counter with a carton of eggs and a frying pan', 'i')
E('gula', r'\bgula\b|manisan', 'white|jar of sugar', 'A kitchen shelf with glass jars of sugar and salt', 'i')
E('garam', r'garam|rempah|\bcili\b|pedas|\blada\b', 'red|chili pepper', 'A spice shelf with colourful jars and small bowls', 'i')
E('kicap', r'kicap|\bsos\b|sambal', 'dark|bottle of soy sauce', 'A dining table with small bowls of sauces beside a plate of rice', 'i')
E('buah', r'\bbuah\b|\bepal\b|pisang|strawberi|durian|limau|anggur|tembikai|nanas', 'red|apple', 'A wet market fruit stall with colourful crates of fruit', 'o')
E('sayur', r'sayur|bawang|tomato|kentang|lobak|cendawan', 'brown|onion', 'A morning wet market with crates of fresh vegetables', 'o')
E('coklat', r'coklat|biskut|gula-gula|aiskrim|ais krim|keropok', 'dark|chocolate bar', 'A snack shelf in a small shop, neatly arranged and brightly lit', 'i')
E('daging', r'daging|udang|sosej', 'golden|roast chicken', 'A clean kitchen counter with a steel tray under soft white light', 'i')
E('air', r'\bair\b|minuman|botol|\bjus\b|\bhaus\b', 'clear|plastic water bottle', 'A water cooler and a glass of cold water on a sunlit table', 'i')
E('cawan', r'cawan|gelas|\bmug\b|pinggan|mangkuk|\bsudu\b|garpu|pisau', 'white|ceramic cup', 'A kitchen shelf with neatly stacked plates, bowls and cups', 'i')
E('restoran', r'restoran|kedai makan|gerai|warung|mamak|makanan|\bmenu\b', None, 'An empty mamak restaurant at night with plastic chairs, steel tables and neon light', 'o')

# ---------- badan & sains ----------
E('mata', r'\bmata\b|penglihatan|rabun|silau|berkelip', 'black|pair of eyeglasses', 'A clear blue morning sky with soft white clouds and sunlight', 'o')
E('telinga', r'telinga|\bbunyi\b|\bsuara\b|berbunyi|bising|senyap|dengar|\bnada\b|\blagu\b|muzik|bergema', 'black|pair of headphones', 'A silent empty concert hall with rows of red seats and a spotlight on the stage', 'i')
E('otak', r'\botak\b|fikiran|ingatan|\bkepala\b|minda|\bfokus\b|\blupa\b', 'pink|brain model', 'A quiet study room with a bookshelf and a desk lamp glowing', 'i')
E('jantung', r'jantung|degup|\bnadi\b|darah', 'red|heart shaped balloon', 'A calm hospital corridor with soft lights and an empty bench', 'i')
E('kulit', r'\bkulit\b|jerawat|peluh|merinding|menggigil', None, 'A bathroom shelf with plain unlabelled skincare bottles and a soft mirror light', 'i')
E('panas', r'\bpanas\b|terik|bahang|haba', 'yellow|sun hat', 'A hot sunlit field with heat haze rising from the ground', 'o')
E('sejuk', r'\bsejuk\b|\bais\b|dingin|salji', 'clear|glass of ice cubes', 'A frosty cold room with a misted window and pale blue light', 'i')
E('gigi', r'\bgigi\b|ngilu|\bmulut\b|berus gigi|\bkuku\b|rambut', 'blue|toothbrush', 'A clean bathroom shelf with a toothbrush cup and a mirror', 'i')
E('perut', r'perut|lapar|kenyang|\bmakan\b|pencernaan', 'white|dinner plate', 'A dining table set for a meal with plates and cutlery and empty chairs', 'i')
E('doktor', r'doktor|hospital|\bubat\b|klinik|\bsakit\b|demam|bedah', 'white|medicine bottle', 'A quiet clinic waiting area with rows of empty chairs and a bright window', 'i')
E('bayi', r'\bbayi\b|kanak-kanak|\bbudak\b|mainan|buaian', 'colourful|toy block', 'A bright nursery room with a wooden cot and soft toys', 'i')
E('hujan', r'hujan|ribut|mendung|petir|guruh|\bkilat\b|banjir|lencun', 'dark grey|storm cloud with a few raindrops', 'Kuala Lumpur city skyline under heavy dark grey storm clouds, wet-looking rooftops')
E('langit', r'langit|\bawan\b|pelangi|matahari|terbit|terbenam|senja|subuh|fajar', 'fluffy|white cloud', 'A wide open sky at golden hour with soft clouds above the city')
E('bulan', r'\bbulan\b|bintang|angkasa|planet|galaksi|roket|satelit', 'glowing|full moon', 'A dark night sky filled with stars above a quiet hillside', 'f')
E('laut', r'\blaut\b|pantai|ombak|pulau|\bselam\b|renang|kolam|sungai|tasik', 'blue|beach ball', 'A calm tropical beach at sunrise with gentle waves and empty sand', 'f')
E('gunung', r'gunung|\bbukit\b|hutan|rimba|\bgua\b|lembah|air terjun', 'green|pine tree', 'A misty green mountain slope with tall trees and soft morning fog', 'f')
E('pokok', r'pokok|\bdaun\b|bunga|rumput|taman|kebun|tumbuh|\bakar\b|benih|kelapa', 'green|potted plant', 'A quiet garden with trimmed green grass, flowers and a stone path', 'o')
E('tanah', r'\btanah\b|\bpasir\b|\bbatu\b|gurun|debu|lumpur', 'grey|large rock', 'A dry rocky ground with scattered stones under a wide sky', 'o')
E('bateri', r'bateri|elektrik|wayar|kabel|pengecas|litar|\bkuasa\b|\barus\b', 'yellow|battery', 'A wall socket with a charging cable and a soft glow in a dark room', 'i')
E('telefon', r'telefon|\bphone\b|\bskrin\b|mesej|notifikasi|aplikasi|media sosial|\bsms\b|panggilan', 'black|smartphone with a blank screen', 'A bedside table at night with a phone lying flat with its screen turned down and a lamp on', 'i')
E('komputer', r'komputer|laptop|keyboard|papan kekunci|tetikus|internet|wifi|\bemail\b|digital|\bkod\b', 'silver|laptop with a blank screen', 'A tidy office desk with a closed laptop, a notebook and a cup of coffee', 'i')
E('kamera', r'kamera|\bfoto\b|\bvideo\b|filem|panggung|wayang|cctv', 'black|camera', 'An empty cinema hall with rows of red seats and a dark screen', 'i')
E('jam', r'\bjam\b|minit|\bsaat\b|penggera|\bdetik\b', 'round|wall clock', 'A wall clock above a doorway with soft daylight in an empty hallway', 'i')
E('kalkulator', r'kalkulator|nombor|angka|kira-kira|peratus|mengira|formula|matematik', 'black|calculator', 'A tidy desk with a calculator, a pencil and a stack of papers, no writing visible', 'i')
E('radio', r'\bradio\b|mikrofon|pembesar suara|speaker|gitar|piano', 'black|retro radio', 'A small music room with a guitar stand and warm wood panels', 'i')

# ---------- tempat awam & kerja ----------
E('pejabat', r'pejabat|mesyuarat|\bbos\b|pekerja|syarikat|\bkerja\b|bekerja|kubikel|jawatan|pekerjaan|kerjaya', 'black|office chair', 'An empty open-plan office with rows of desks and a city view through glass windows', 'i')
E('bank', r'\bbank\b|\bakaun\b|\bcek\b|kad kredit|\batm\b', 'grey|piggy bank', 'A quiet modern bank lobby with polished floors and empty counters', 'i')
E('wang', r'\bwang\b|\bduit\b|ringgit|\brm\d|tunai|syiling|simpanan|menyimpan|belanja|\bharga\b|\bgaji\b|bonus', 'gold|coin', 'A wooden table with neat stacks of coins and a small notebook, no writing visible', 'i')
E('kedai', r'\bkedai\b|pasar raya|membeli|\bbeli\b|jualan|diskaun|jenama|pemasaran|\biklan\b', 'brown|paper shopping bag', 'A bright supermarket aisle with full shelves and an empty shopping trolley', 'i')
E('mall', r'pusat beli-belah|\bmall\b|beli-belah|kompleks', 'red|shopping trolley', 'An empty shopping mall atrium with a polished floor and tall plants', 'i')
E('hotel', r'hotel|resort|penginapan|\blobi\b|tetamu', 'gold|hotel service bell', 'A hotel lobby with a marble floor and a reception desk, empty and quiet', 'i')
E('sekolah', r'sekolah|\bkelas\b|\bguru\b|pelajar|universiti|peperiksaan|belajar|kuliah|papan hitam', 'yellow|pencil', 'An empty classroom with wooden desks and a blackboard with no writing', 'i')
E('perpustakaan', r'perpustakaan|\bbuku\b|membaca|bacaan|novel|penulis|menulis|\btulis\b|\bpen\b|pensil|dakwat|kertas|\bnota\b|\bsurat\b|sampul', 'brown|closed hardcover book', 'A quiet library with tall shelves of books and warm reading lamps', 'i')
E('kotak', r'\bkotak\b|bungkusan|paket|kurier|karton|bungkus', 'brown|cardboard box', 'A warehouse corner with neatly stacked cardboard boxes', 'i')
E('plastik', r'plastik|\bkaca\b|\bbesi\b|keluli|logam|aluminium|\bgetah\b|kitar semula|sampah|kilang|\bbahan\b', 'transparent|plastic bottle', 'An empty factory floor with conveyor belts and soft overhead light', 'i')
E('bangunan', r'bangunan|menara|pencakar|konkrit|jambatan|binaan|pembinaan|\bbandar\b|kuala lumpur|\bkl\b', 'white|safety helmet', 'Kuala Lumpur skyline at dusk with tall glass towers and a glowing sky')
E('stadium', r'stadium|\bbola\b|sukan|lumba|gelanggang|pertandingan|rekod', 'white|football', 'An empty football stadium at dusk with floodlights on and a green pitch', 'o')
E('masjid', r'masjid|surau|solat|azan|sujud|mihrab|jemaah|tahajud', 'green|prayer mat', 'An empty mosque prayer hall with a patterned carpet and soft golden light through arched windows', 'i')
E('muzium', r'muzium|pameran|galeri|lukisan|patung|artifak', 'bronze|statue', 'A quiet museum gallery with display cases and soft spotlights', 'i')
E('padang', r'padang|jogging|berjalan|jalan kaki|berlari|parkir|tempat letak', 'orange|cone', 'A quiet park with a jogging path and tall rain trees in morning light', 'o')
E('kaunter', r'kaunter|\btiket\b|menunggu|beratur|barisan|giliran', 'red|rope barrier post', 'A public service counter hall with numbered queue stands and empty benches', 'i')

# ---------- kewangan / emas ----------
E('hutang', r'hutang|pinjaman|ansuran|\briba\b|\bbayar\b|\bbil\b|faedah|\bkredit\b', 'white|stack of envelopes', 'A dim desk with a pile of unopened envelopes and a small desk lamp', 'i')
E('inflasi', r'inflasi|harga barang|kos sara hidup|naik harga|\bmahal\b|nilai wang|kuasa beli', 'brown|shopping basket', 'A grocery shelf with neat price tag holders and no printed numbers', 'i')
E('kebal', r'bilik kebal|\bkebal\b|peti besi|peti keselamatan|\bsafe\b', 'steel|safe box', 'Inside a secure bank vault, thick round steel vault door open, shelves of shiny gold bars, cool lighting', 'f')
E('krisis', r'krisis|kemelesetan|ekonomi|resesi|kegawatan|pasaran|saham|pelaburan|melabur|pelabur', 'brown|paper bag', 'A city financial district street at dusk with glass towers and dark clouds', 'o')

# ---------- Sirah & suasana ----------
E('kurma', r'kurma|oasis', 'brown|date palm tree', 'A green oasis with tall date palms and a small pond reflecting the sky')
E('unta', r'\bunta\b|kafilah|musafir', 'brown|camel', 'An empty desert caravan trail with long footprints in the sand and a distant horizon')
E('gurun', r'gurun|padang pasir|bukit pasir|panas terik', None, 'Wide golden desert dunes under a pale sky, no one in sight')
E('makkah', r'makkah|kaabah|mekah|\bsafa\b|marwah|zamzam', 'black|cube shaped stone structure draped in dark cloth with no writing', 'A vast stone courtyard at dawn with a still quiet atmosphere and pale light on the ground', 'f')
E('madinah', r'madinah|yathrib|kubah|menara masjid|nabawi|\bquba\b', None, 'A calm palm grove beside a low stone wall with a distant dome at sunrise', 'f')
E('al_quran', r'quran|mushaf|\bayat\b|\bsurah\b|wahyu|\bdoa\b|berdoa|zikir|tasbih', 'wooden|book stand holding a closed book', 'A wooden reading stand with a closed book on a carpet in a quiet corner of a prayer hall', 'i')
E('sedekah', r'sedekah|infaq|zakat|derma|bersedekah|\bharta\b|hadiah|wasiat|amanah', 'brown|small cloth pouch', 'A simple wooden table with a small cloth pouch and a lantern at night', 'i')
E('perigi', r'perigi|timba|mata air|sumur', 'wooden|water bucket with a rope', 'A stone well in a dry yard with a bucket and a coil of rope in the morning light', 'o')
E('lentera', r'lentera|pelita|obor|\bapi\b|unggun|kebakaran|bakaran|terbakar|\basap\b', 'glowing|oil lantern', 'A quiet night scene with a single lantern glowing beside a stone wall', 'o')
E('khemah', r'khemah|\bkem\b|berkhemah', 'beige|tent', 'A lone tent pitched on sandy ground under a field of stars', 'f')
E('pasar_lama', r'\bpasar\b|berniaga|perniagaan|dagang|peniaga|jual beli', 'brown|woven basket', 'An old open-air market lane with empty wooden stalls and woven baskets in warm light', 'o')
E('bukit_uhud', r'uhud|\bhira\b|lereng|puncak', 'grey|stone', 'A rocky hill slope at sunrise with long shadows and scattered stones', 'o')
E('bendera', r'bendera|panji|perisai|kepimpinan|pemimpin', 'red|flag on a pole with no markings', 'A hilltop with a flagpole and a wide cloudy sky', 'o')

# ---------- profesion / tempat kerja (watak cerita Emas) ----------
E('lori', r'\blori\b|tangki minyak|pemandu lori|kontena', 'red|tanker lorry', 'A highway truck stop at dawn with a parked tanker lorry and an empty road')
E('ehailing', r'e-hailing|teksi|grab\b|penumpang', 'white|car with a phone holder on the dashboard', 'A city curb at night with a parked car and glowing shop lights behind it')
E('nelayan', r'nelayan|jaring|pukat|bot nelayan', 'wooden|small fishing boat', 'A wooden fishing boat on a calm sea at dawn with a pink horizon')
E('ladang', r'petani|ladang|sawit|pekebun|padi|sawah|tanaman', 'green|oil palm fruit bunch', 'An oil palm plantation road under a bright blue sky with rows of palms')
E('pasar_malam', r'pasar malam|peniaga|penjaja|gerai|kedai runcit|runcit', 'striped|stall umbrella', 'A pasar malam row of empty stalls under strings of warm lights')
E('bomba', r'bomba|polis|pengawal keselamatan|pengawal|konstabel', 'red|fire extinguisher', 'A fire station garage with a red fire engine parked and the doors wide open', 'o')
E('gunting', r'gunting rambut|kedai gunting|tukang gunting|salon', 'steel|pair of scissors', 'A barber shop interior with a chair, a big mirror and a row of combs', 'i')
E('studio_kreatif', r'pereka|grafik|freelancer|pekerja bebas|penulis lepas|kreatif|jurugambar', 'black|drawing tablet', 'A creative home studio desk with a drawing tablet, plants and a lamp', 'i')
E('juruelektrik', r'juruelektrik|kabel elektrik|menara telekomunikasi|menara|talian', 'orange|spool of cable', 'A tall utility pole against an evening sky with cables stretching across', 'o')
E('lukisan_pelan', r'jurutera|arkitek|jurukur|pelan|kejuruteraan', 'white|rolled blueprint', 'A drafting desk with rolled blueprints, a ruler and a lamp', 'i')
E('farmasi', r'farmasi|jururawat|pembantu perubatan|wad\b', 'white|first aid box', 'A clean pharmacy counter with neat shelves of unlabelled boxes', 'i')
E('dapur_kedai', r'tukang masak|chef|tukang roti|pembuat kek|kedai kek|kafe', 'white|chef hat', 'A restaurant kitchen with steel counters and hanging pots', 'i')
E('tukang', r'tukang|mekanik|bengkel|tukang kayu|pembaikan|kimpalan', 'orange|toolbox', 'A tidy workshop with a workbench, hanging tools and a wooden stool', 'i')
E('pasar_raya_rak', r'pasar raya|juruwang|kaunter bayaran|troli', 'red|shopping trolley', 'A supermarket checkout lane, empty and brightly lit', 'i')
E('sekolah_guru', r'cikgu|pensyarah|tadika|pengetua', 'wooden|school desk', 'A bright classroom with a green board with no writing and rows of wooden desks', 'i')
E('lapangan_terbang', r'juruterbang|anak kapal|pramugari|juruteknik penerbangan|hangar', 'white|small airplane', 'An aircraft hangar with a parked plane and high windows letting in daylight', 'i')

# ---------- haiwan (prop sahaja; latar tiada haiwan) ----------
E('burung', r'burung|gagak|helang|merpati|\bayam\b|\bitik\b|angsa|bangau', 'black|crow', None)
E('anjing', r'anjing(?! laut)|puppy|serigala', 'brown|dog sitting upright', None)
E('tikus', r'tikus|hamster|kelinci|arnab|tupai', 'grey|mouse', None)
E('kuda', r'\bkuda\b|keldai|lembu|kambing|biri-biri|kerbau|gajah|harimau|\bsinga\b|beruang', 'brown|horse standing', None)
E('anjing_laut', r'anjing laut', 'grey|seal sitting upright', 'An empty aquarium viewing hall with a large glass tank and blue water light', 'i')
E('ikan', r'\bikan\b|ikan paus|lumba-lumba|ketam|sotong|penyu', 'silver|fish', None)
E('serangga', r'serangga|lebah|semut|nyamuk|lalat|kupu-kupu|rama-rama|labah-labah|kumbang', 'yellow|bee', None)
E('ular', r'\bular\b|katak|buaya|cicak|biawak|kura-kura', 'green|frog', None)

HAIWAN = {'burung', 'anjing', 'tikus', 'kuda', 'ikan', 'serangga', 'ular', 'kucing'}

# ---------- kolam latar sandaran ----------
UMUM = [
    ('terrace_house_street', 'A Malaysian terrace house street with neat gates, parked cars and a few potted plants', 'o'),
    ('kl_skyline', 'Kuala Lumpur skyline with tall towers and a calm wide sky', 'o'),
    ('mamak_kosong', 'An empty mamak restaurant with plastic chairs, steel tables and a glass of teh tarik', 'i'),
    ('meja_pejabat', 'A tidy wooden office desk with a closed laptop, a notebook and a cup of coffee', 'i'),
    ('ruang_tamu_moden', 'A modern living room with a soft sofa and a large window', 'i'),
    ('gerabak_lrt', 'An empty light-rail train carriage with rows of seats and handrails', 'i'),
    ('pasar_basah', 'A morning wet market area with stacked vegetable crates, empty and quiet', 'o'),
    ('taman_awam', 'A quiet public park with a jogging path and tall rain trees', 'o'),
    ('kaunter_dapur', 'A kitchen counter with a rice cooker, a few plates and a kettle', 'i'),
    ('bilik_lampu', 'A bedroom with an unmade bed and a warm bedside lamp', 'i'),
    ('atrium_mall', 'An empty shopping mall atrium with a polished floor and tall plants', 'i'),
    ('stesen_minyak', 'A petrol station forecourt at dusk with empty pumps and no signs or brand names', 'o'),
    ('lorong_belakang', 'A narrow back lane of a Malaysian shophouse row with a metal shutter and a wet pavement', 'o'),
    ('jambatan_sungai', 'A pedestrian bridge over a calm river with the city lights in the distance', 'o'),

    ('kedai_runcit', 'A small Malaysian sundry shop with open shelves, a counter and a bright hanging sign with no text', 'o'),
    ('bus_stop_hujan', 'A bus stop bench by a wet road with raindrops falling and a lamp post glowing', 'f'),
    ('padang_sekolah', 'A school field with a football goalpost, a running track and a clear sky', 'o'),
    ('surau_luar', 'A small neighbourhood prayer room building with a green roof and palm trees', 'o'),
    ('lorong_kedai', 'A shophouse corridor with five-foot-way arches, tiled floor and hanging lanterns', 'o'),
    ('tangga_flat', 'A low-cost flat stairwell with colourful railings and potted plants', 'o'),
    ('kolam_ikan', 'A neighbourhood pond with lily pads, a wooden bridge and soft light', 'o'),
    ('lobi_bangunan', 'A modern building lobby with a marble floor, a plant and a glass door', 'i'),
    ('bilik_anak', 'A bedroom with a bunk bed, toys on the floor and a colourful rug', 'i'),
    ('beranda_rumah', 'A house veranda with a rocking chair, potted plants and a view of the garden', 'o'),
    ('hentian_rehat', 'A highway rest stop with picnic tables, trees and a quiet car park', 'o'),
    ('dapur_pagi', 'A kitchen at breakfast time with a kettle, bread and a window full of light', 'i'),
    ('jalan_kampung', 'A quiet kampung road with wooden houses on stilts and banana trees', 'o'),
    ('pejabat_malam', 'An office floor at night with a few desk lamps still on and a view of the city', 'f'),
    ('stesen_bas', 'A busy-looking but empty bus terminal with rows of bus bays and a high roof', 'o'),
    ('dewan_makan', 'A school canteen with long tables, benches and a service counter', 'i'),]

SIRAH = [
    ('gurun_subuh', 'Wide golden desert dunes at dawn with a pale pink sky and long soft shadows', 'f'),
    ('oasis_kurma', 'A green oasis with tall date palms and a small pond reflecting the sky', 'f'),
    ('halaman_masjid', 'A stone courtyard of an early mosque with a low wall, palm trunks as pillars and soft morning light', 'f'),
    ('malam_bintang', 'A clear desert night with a sky full of stars above a sleeping stone-walled settlement', 'f'),
    ('lorong_batu', 'A narrow sandy alley between old mud-brick houses with long shadows and a wooden door', 'f'),
    ('lereng_bukit', 'A rocky hill slope under a wide sky at sunrise with scattered stones', 'f'),
    ('perigi_batu', 'A stone well in a dry yard with a bucket and a coil of rope in the morning light', 'f'),
    ('kebun_kurma', 'A quiet palm grove with irrigation channels and dappled sunlight', 'f'),
    ('jalan_kafilah', 'An empty desert caravan trail with long footprints in the sand under a hot hazy sky', 'f'),
    ('rumah_tanah', 'The doorway of a simple mud-brick house with a woven mat and an oil lantern glowing inside', 'f'),
    ('halaman_kurma', 'A sunlit courtyard with a single date palm trunk and a woven mat spread on the sand', 'f'),
    ('bukit_senja', 'Dark rocky ridges at sunset under a deep orange sky', 'f'),
    ('dataran_embun', 'A wide dusty plain at dawn with a thin layer of morning mist', 'f'),
    ('gerbang_batu', 'An old stone gateway at dusk with a lantern hanging above it', 'f'),
    ('tikar_pelita', 'A woven mat with a clay water jug and a small oil lamp inside a bare mud-brick room', 'f'),
    ('ladang_hijau', 'Green irrigated fields beside a low mud wall under a bright sky', 'f'),
    ('angin_pasir', 'Wind-blown sand ridges with a thin veil of dust and a low sun', 'f'),
    ('tebing_cahaya', 'A narrow canyon with warm sunlight falling on a sandstone wall', 'f'),
    ('kolam_batu', 'A shallow stone basin of clear water reflecting a pale sky', 'f'),
    ('lorong_pelita', 'A quiet alley at night lit by a single hanging lantern', 'f'),
]

# pivot: adegan renungan (selepas "tapi ada satu perkara lebih menarik")
RENUNGAN = [
    ('tingkap_hujan', 'A window at night with raindrops on the glass and a lit desk lamp inside', 'f'),
    ('meja_malam', 'A desk at night with a single warm lamp, a closed notebook and a cup of tea', 'f'),
    ('balkoni_senja', 'A high-rise balcony at dusk overlooking city lights and a deep blue sky', 'f'),
    ('koridor_sunyi', 'A long quiet corridor with a warm light at the far end', 'f'),
    ('bandar_subuh', 'A city street before dawn with soft blue light and empty roads', 'f'),
]

# penutup bukan-emas
PENUTUP = [
    ('ruang_tamu_senja', 'A comfortable living room at sunset with warm light falling across a sofa and a wooden floor', 'f'),
    ('serambi_pagi', 'A terrace house front porch in the early morning with soft golden sunrise and a peaceful quiet street', 'f'),
    ('meja_makan_malam', 'A dining table at night with a warm hanging lamp and two empty chairs', 'f'),
    ('kl_fajar', 'Kuala Lumpur skyline at dawn with a gentle orange glow behind the towers', 'f'),
]

# penutup emas (urutan: pautan, bilik kebal, kedai emas, rumah selesa, pagi tenang)
EMAS = [
    ('cahaya_jongkong', 'A single beam of warm light falling on a small gold bar on a dark wooden desk, deep shadows around it', 'f'),
    ('bilik_kebal', 'Inside a secure bank vault, thick round steel vault door open, shelves of shiny gold bars, cool lighting', 'f'),
    ('kedai_emas', 'Interior of a modern gold shop with clean glass display counters filled with gold bars and jewellery, bright warm spotlights, empty and quiet', 'f'),
    ('rumah_selesa', 'A comfortable Malaysian family home living room with a soft sofa, wooden floor and a small gold bar resting on the coffee table, warm lamp light, calm and secure mood', 'f'),
    ('pagi_tenang', 'A terrace house front porch at sunrise with golden light and a neat garden, peaceful hopeful mood', 'f'),
]

# prop sandaran mengikut tema
PROP_UMUM = [
    ('jam_loceng', 'red', 'alarm clock'), ('cawan_kopi', 'white', 'coffee cup with steam'),
    ('mentol', 'glowing', 'light bulb'), ('buku_nota', 'brown', 'closed notebook'),
    ('kunci', 'brass', 'door key'), ('payung_biasa', 'blue', 'open umbrella'),
    ('beg_kertas', 'brown', 'paper shopping bag'), ('kalkulator', 'black', 'calculator'),
]
