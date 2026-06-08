# generate_fake_zambian_data_100k_more_names.py
# Produces a text file of fictional Zambian-style wordlist combinations (100k persons, multiple per person).
# WARNING: All entries are synthetic and labeled FICTIONAL. Use only for testing/dev.

import random
from datetime import datetime, timedelta

NUM_ROWS = 1000000
OUTPUT_FILE = "/usr/share/wordlists/fake_zambian_wordlist2.txt"

# --- Expanded name pools by (broad) tribe/ethnic group (fictional usage) ---
# These lists are enlarged for testing variety. Not intended to identify real people.

tribes = {
    "Bemba": {
        "male": [
            "Mapalo","Chileshe","Mwansa","Kabwe","Mumba","Mulenga","Siame","Lusambo",
            "Chibwe","Kasonde","Phiri","Mwewa","Chilombo","Mwanza","Sakala","Mwila",
            "Chibuye","Mwela","Chipungu","Chishimba","Chitundu","Chibale","Bwalya",
            "Chidongo","Chimfwembe","Kamusa","Kamoto","Mufunda","Mupeta","Chituluka",
            "Chisala","Chibamba","Chisanga","Chileshi","Mwamba","Chikoti","Mwanjici",
            "Chongo","Mulabi","Sikazwe","Chikopa","Sakala","Kapeya","Munkombwe",
            "Simfukwe","Chibowa","Munyina","Chilulumo","Mweemba","Chintala","Chinyama",
            "Bukata", "Chilufya", "Kabinda", "Mpundu", "Mutepa", "Mwape", "Chalo",
            "Mutale", "Ngosa", "Mubanga", "Chanda", "Mumbi", "Mwaba",
            "Chuma", "Kangwa", "Kasomo", "Kasuba", "Kayokwa", "Moomba", "Nsofwa",
            "Ntanda", "Wankumbu", "Chibeka", "Chitoshi", "Chola", "Kalonde", "Kalumba",
            "Lupupa", "Nkaka", "Bupe", "Chibinda", "Chipepo", "Chita", "Kafula", "Kalenga", "Kalinda"
        ],
        "female": [
            "Mutinta","Chansa","Chipo","Mwila","Mwaka","Lusungu","Nangwale","Mwiinga",
            "Akashi","Mwamba","Nomba","Kutula","Tilya","Mpundu","Namukolo","Nela",
            "Fumu","Tula","Chishi","Chilufya","Chibeka","Chitundu","Musonda","Mwanza",
            "Ntambi","Chimbala","Chileshe","Chisomo","Chikatipa","Mulenga","Lufumo",
            "Nashinga","Nalule","Namata","Nawa","Lusaba","Mubanga","Mukulu","Namata",
            "Ndekwe","Nalubowa","Chileshi","Mwansa","Mukosha","Chimfwembe","Naliaka",
            "Namachila","Chitundu","Chimfwa","Nankoma","Munyika",
            "Alinafe", "Ngosa", "Mutale", "Mumbi", "Mwape", "Chilufya", "Chishimba",
            "Natasha", "Bupe", "Chama", "Chikonde", "Kabamba", "Kaluba", "Kasuba"
        ],
        "surnames": [
            "Chibale","Mulenga","Banda","Kaunda","Phiri","Mbewe","Mwansa","Sitali",
            "Zimba","Katongo","Nkombo","Simbao","Chomba","Kaluba","Kapena","Bwalya",
            "Kunda","Mwanza","Lungu","Mwila","Sikazwe","Chileshe","Chibwe","Kasonde",
            "Mufuka","Chansa","Tembo","Mwape","Mupupa","Nkhoma","Mwanjolo","Kapembwa",
            "Kapamba","Chitumbo","Mfula","Kaluba","Sikota","Mulenga-Ngoma","Chitundu",
            "Chisanga","Mushota","Chibumba","Chibesa","Kaponda","Mwamba","Sakala",
            "Mubanga","Chibale-Mbewe","Nsefu","Kanyama",
            "Chalo", "Katamba", "Sunga", "Mubanga", "Mumbi", "Mutale", "Mwaba", "Mwape",
            "Ngosa", "Chanda", "Kabwe", "Musonda",
            "Chuma", "Kangwa"
        ]
    },

    "Nyanja_Chewa": {
        "male": [
            "Joseph","Patrick","Charles","Ephraim","Kondwani","Davie","Lazaro","Winston",
            "Victor","Benjamin","Daniel","Kenneth","Allan","Brighton","Benson","Gideon",
            "Felix","Goodman","Paul","Tafadzwa","Collins","Bruno","Dennis","Elisha",
            "Felix","Gabriel","Harold","Isaac","Japheth","Kelvin","Lazarus","Moses",
            "Obed","Percy","Raymond","Samuel","Terrence","Umar","Vincent","Walter",
            "Xavier","Yusuf","Zackary","Ambrose","Baptist","Caleb","Derek","Evan",
            "Chifundo", "Chifuniro", "Chikondi", "Gunduzani", "Chifumu", "Kumbukani",
            "Alinafe", "Chikumbutso", "Chimwemwe", "Chipiliro", "Chiyembekezo",
            "Dalitso", "Fatsani", "Ganizani", "Khumbo", "Limbani", "Limbikani",
            "Madalitso", "Mavuto", "Mayamiko", "Mayeso", "Mphatso", "Mtendere",
            "Mwayi", "Mwenya", "Pemphero", "Pilirani", "Takondwa", "Tamandani",
            "Thokozani", "Tionge", "Tiyamike", "Wongani", "Yamikani", "Zikomo"
        ],
        "female": [
            "Grace","Rose","Mercy","Annie","Esther","Rebecca","Lilian","Selina","Chikondi",
            "Thandiwe","Ruth","Martha","Lydia","Flora","Naomi","Prisca","Doreen","Agnes",
            "Loveness","Thoko","Beatrice","Catherine","Deborah","Evelyn","Frances",
            "Gladys","Helen","Irene","Joan","Kavita","Lucy","Mabel","Nora","Olive",
            "Patience","Queenie","Rachael","Sandra","Tracy","Ursula","Violet","Winifred",
            "Xenia","Yvonne","Zainab","Adelaide","Brenda","Caroline","Dinah","Eunice",
            "Alinafe", "Chifundo", "Chikondi", "Chimwemwe", "Tiwonge",
            "Tadala", "Thoko", "Tiwonge"
        ],
        "surnames": [
            "Chirwa","Mwale","Phiri","Moyo","Zulu","Chilufya","Chitundu","Mbewe",
            "Kunda","Simons","Phiri-Moyo","Nkhata","Mphande","Nguwo","Mwaungulu","Banda",
            "Mwansa","Mvula","Nash","Chibesa","Chikopa","Chinyama","Nkhomo","Mwenda",
            "Mumba","Kawana","Jere","Chikoti","Mphande-Ngoma","Mwila","Mbewe-Kaunda",
            "Mang'ombe","Chimango","Muwowo","Chizuma","Phiri-Chirwa","Tembo","Mpezeni",
            "Chitedze", "Nkhoma", "Mlotshwa", "Sibande", "Nthara", "Nkosi", "Chisi", "Soko", "Thole", "Gama",
            "Chifundo", "Chikondi"
        ]
    },

    "Tonga": {
        "male": [
            "Sikazwe","Kandeta","Mbewe","Mwanza","Sikatana","Chama","Kalumba","Kunda",
            "Sikalima","Katumwa","Hamudulu","Chilenje","Sikabwe","Juma","Benson","Mushota",
            "Chilenga","Nkumbula","Sipalo","Mbye","Buchedo","Busiku","Chimuka","Chimfwa",
            "Chitambi","Chitundu","Dalitso","Dombo","Eliya","Festo","Gideon","Harrison",
            "Ibrahim","Japheth","Kelson","Lackson","Mafule","Nasonde","Obed","Philemon",
            "Quincy","Robson","Sikunda","Temba","Ulemu","Vinson","Willy","Xolani",
            "Lweendo", "Junza", "Mainza", "Moono", "Muchindu", "Muntanga", "Ayanda", "Twalumba",
            "Chimunya", "Cholwe", "Munsaka", "Sabwacha", "Twaambo", "Banji",
            "Hakainde", "Hichilema", "Malambo"
        ],
        "female": [
            "Nsoni","Chilufya","Mwaka","Mupeta","Sikota","Nkhoma","Nyangwe","Chisalita",
            "Munyima","Kakonzi","Chisala","Mbewe","Nawa","Lacksona","Mbuyi","Nene",
            "Chisomo","Lusungu","Mbalu","Nte","Cholwe","Chimwala","Dalila","Eunike",
            "Faithlyn","Gloria","Hazel","Imelda","Josephine","Kafwafwa","Loveness",
            "Martha","Nicola","Olivia","Prudence","Querida","Ruthlyn","Sibyl","Tendai",
            "Ulamila","Verity","Wafaa","Xoliswa","Yona","Zenobia",
            "Lweendo", "Junza", "Mainza", "Aumbi",
            "Beenzu", "Lusomo", "Mazuba", "Linda", "Mapenzi"
        ],
        "surnames": [
            "Mumba","Sikazwe","Zimba","Kanyama","Mwenda","Tembo","Chintu","Ngoma",
            "Mushota","Kapasa","Chisala","Simakando","Kawana","Kang’ombe","Sikota",
            "Kapembwa","Kapala","Chilangwa","Chisomo","Kampyongo","Kafwafwa","Lukombo",
            "Makasa","Mweemba","Mung'omba","Nyondo","Pemba","Sikombe","Temba","Yamba",
            "Moono", "Muchindu", "Muntanga",
            "Chimuka", "Cholwe"
        ]
    },

    "Lozi": {
        "male": [
            "Lubinda","Sikombe","Mwanawina","Kumalo","Kasonde","Mong'ombe","Likando",
            "Ndlovu","Sikazwe","Valentine","Tito","Sipalo","Mwanawasa","Phiri","Mbuyi",
            "Benson","Chifundo","Denzil","Elias","Franco","Godfrey","Hastings","Isaiah",
            "Joel","Kagiso","Lazarus","Mandla","Ndonga","Oswald","Philemon","Roland",
            "Stephan","Tatenda","Ulemu","Victor","Wellington","Xolani","Yusuf","Zanele",
            "Amusaa", "Akasiwa", "Kaneta", "Luneta", "Mukelabai", "Muyunda", "Sitali", "Akabana", "Limpo", "Lungowe", "Simataa", "Mubuyaeta",
            "Akalemwa", "Mwanalushi", "Kunyima", "Nalukena", "In'utu", "Akebu", "Lisulo", "Amukena", "Isikanda"
        ],
        "female": [
            "Nangolo","Kalonga","Luyando","Milika","Munyanga","Nang’oma","Lubuto",
            "Chimwemwe","Tendai","Makosa","Lufuma","Masebo","Nala","Sinalo","Makheni",
            "Adela","Beata","Cecilia","Diana","Emelda","Felicia","Gwendoline","Honora",
            "Ivy","Jacinta","Kefilwe","Lillian","Marjorie","Nadia","Ophelia","Philipa",
            "Quintina","Ruth","Seline","Teresa","Uma","Violet","Winny","Xena",
            "Akasiwa", "Limpo", "Lungowe",
            "Lineo"
        ],
        "surnames": [
            "Makulilo","Zambezi","Munyukwe","Luhanga","Chibangu","Kaunda","Moyo",
            "Munyemba","Kazunga","Masebo","Chiyawa","Nkomo","Phiri","Masiye","Kanyama",
            "Lungu","Mwape","Namukonde","Chileshe","Simakando","Chilala","Chisanga",
            "Kapembwa","Mulenga","Sikombe","Sikunya",
            "Mukelabai", "Muyunda", "Sitali", "Simataa", "Mubuyaeta",
            "Amusaa", "Akabana"
        ]
    },

    "Kaonde": {
        "male": [
            "Chisala","Mwila","Lukonde","Mutale","Chibale","Mweemba","Lisulo","Zuzu",
            "Chikata","Kang'ombe","Mulenga","Mufunde","Kumwenda","Kalumba","Simoonga",
            "Ambrose","Benson","Chomba","Dumisani","Eli","Fackson","Gervas","Hector",
            "Ishmael","Julius","Kafele","Laban","Mafule","Nasonde","Orlando","Philip",
            "Buwame", "Juba", "Kabinda", "Kabinga", "Kafumukache", "Bibusa", "Buneme", "Mangimela", "Mpotela", "Kampotela",
            "Kakubo", "Kakumi", "Kaoma", "Kapama", "Kapande", "Kapeshi", "Kasongo",
            "Kibamba", "Kilambe", "Kilobo", "Kyabu", "Kyapalusa", "Kyuma", "Lukumo", "Kabemba", "Kasosa", "Kalota", "Kabotolo", "Kitengwe", "Kipiji"
        ],
        "female": [
            "Mutinta","Mwanawina","Namulondo","Nazwa","Chifunda","Lumbo","Nawina",
            "Nasilele","Nalishebo","Chiku","Naliaka","Kasilika","Lunda","Musole","Mulenga",
            "Aisha","Belinda","Cynthia","Dolores","Estelle","Florence","Grace","Hannah",
            "Imani","Janet","Keisha","Lydia","Magdalene","Nora","Opal","Patricia",
            "Buwame", "Juba", "Kabinda", "Bibusa", "Buneme",
            "Butemwe", "Buuya", "Kapya", "Kashimbi", "Kimote", "Kyailusa", "Kyapusana",
            "Lumwekesho", "Lusa"
        ],
        "surnames": [
            "Sikazwe","Chunga","Mwanda","Mwanza","Kapalu","Chikopa","Mweemba","Munyinda",
            "Chilala","Kakama","Lukama","Banda","Mupa","Mootu","Chulu","Mufuta","Kanyama",
            "Kapanda","Lubinda",
            "Mangimela", "Mpotela", "Kampotela", "Kibizhabizha", "Kigalika", "Japatama", "Jipampala", "Jishika", "Jikubi", "Jikwikwi",
            "Kaoma", "Kasongo", "Kabemba", "Kasosa", "Kalota"
        ]
    },

    "Lunda": {
        "male": [
            "Sambo","Chikonde","Mundia","Chilupe","Mufunda","Mwamba","Likando","Mafule",
            "Bwalya","Ndhlovu","Chomba","Simbeye","Luyando","Chimbala","Kapembwa",
            "Arthur","Braxton","Clive","Dudley","Ephraim","Ferris","Gideon","Harrison",
            "Kamanyi", "Kamfunti", "Nswana", "Nkisu", "Waami", "Nkundezhi", "Ntemesha",
            "Ntembwa", "Kamanyi", "Kamfunti", "Nswana", "Nkisu", "Waami", "Ntembwa"
        ],
        "female": [
            "Mwaka","Ndaye","Nkoloma","Luyando","Mwape","Ndochi","Munyoka","Mutale",
            "Ndiaye","Mubanga","Chisi","Mufu","Lyeta","Phindelo","Masoka","Agatha",
            "Becky","Carla","Denise","Eunice","Flora","Gertrude",
            "Luwi", "Muzowa", "Wana", "Nkundezhi", "Ntemesha",
            "Nsonyi", "Luwi", "Muzowa", "Wana", "Nsonyi"
        ],
        "surnames": [
            "Lungu","Chabala","Shawa","Mwanza","Kabwe","Nsefu","Ndalama","Simukonda",
            "Chomba","Mwansa","Mulenga","Katongo","Mbewe","Phiri","Kaunda","Kapila",
            "Kambombo","Mwila",
            "Sawila", "Chitedze", "Nkhoma",
            "Kamanyi", "Kamfunti", "Sawila", "Chitedze", "Nkhoma"
        ]
    },

    "Luvale": {
        "male": [
            "Simwinga","Kapelwa","Mulenga","Mushimba","Miti","Chikota","Luntu","Kambwili",
            "Mufuka","Chungu","Kangombe","Mutinta","Sikazwe","Kwenda","Chimbala",
            "Alphonso","Bradley","Cornelius","Dennis","Emmanuel","Francis","Garrison",
            "Zangi", "Kisu", "Kuunda", "Wami", "Masoji", "Kwalisa", "Upahu",
            "Kaumba", "Kakoma", "Kheke", "Masoji", "Kwalisa", "Upahu"
        ],
        "female": [
            "Nang'oma","Mubanga","Mununga","Lusabo","Ndeke","Nsongola","Muleya",
            "Nadzor","Mwila","Chola","Lufuma","Chisala","Ngalula","Nsola","Mulemba",
            "Adele","Binta","Constance","Diana","Evelyn","Felicity","Grace",
            "Zangi", "Wana", "Likoyi", "Lufwelelo", "Sombo", "Musole",
            "Pezo", "Sombo", "Likoyi", "Lufwelelo"
        ],
        "surnames": [
            "Chifumbe","Mukuka","Simwinga","Manda","Chibale","Nshimba","Munyama","Mulamba",
            "Kapenda","Chibuye","Phiri","Mubanga","Chibale","Nzungu","Kalumba","Mukuka",
            "Kachinyama",
            "Kisu", "Kuunda"
        ]
    },

    "Ngoni": {
        "male": [
            "Zimba","Mabena","Mawazo","Ndlovu","Gwala","Sibusiso","Mkhize","Nkosi",
            "Moyo","Dlamini","Kondwani","Makhoba","Sithole","Banda","Gumede","Bongani",
            "Chuma","Dumisani","Erick","Floyd","Gideon","Hlengiwe",
            "Themba", "Sipho", "Sizwe",
            "Themba", "Themba", "Sipho", "Sizwe"
        ],
        "female": [
            "Nosipho","Thandi","Busisiwe","Lindiwe","Bongiwe","Nokuthula","Sibongile",
            "Nomsa","Nokulunga","Zandile","Siphiwe","Gugu","Lerato","Nombeko","Zinhle",
            "Amelia","Belinda","Carmen","Doreen","Esther","Fiona",
            "Thembisa", "Nandi", "Zinhle", "Nthombi",
            "Thembisa", "Nandi", "Nthombi", "Thembisa", "Nandi", "Nthombi"
        ],
        "surnames": [
            "Dlamini","Mlotshwa","Mabena","Ndlovu","Moyo","Nkosi","Sibanda","Gumede",
            "Mkhize","Mthembu","Mzizi","Mlambo","Banda","Gumani","Zuma","Ngwenya",
            "Sibande", "Nthara", "Nkosi", "Chisi", "Soko", "Thole", "Gama",
            "Sipho", "Sipho", "Sibande", "Nthara", "Nkosi", "Chisi", "Soko", "Thole", "Gama",
            "Maseko", "Miti", "Siwela", "Mngoma", "Mvunga", "Hlanzi", "Thwala", "Lukhelo", "Chifire"
        ]
    },

    "Tumbuka": {
        "male": [
            "Chibesa","Chimbalanga","Kamanga","Phiri","Mambo","Chibambo","Mvula","Mphande",
            "Chikoti","Chihana","Kondowe","Mphatso","Kumwenda","Chalama","Benson","Clemens",
            "Daniel","Edgar","Franklin","Gideon","Herbert","Isaac",
            "Kondwani", "Sekani", "Penjani", "Masozi",
            "Bafiske", "Balijekwao", "Bayenkhu", "Vitumbiko", "Muleza", "Tangu"
        ],
        "female": [
            "Kondowe","Chilufya","Tiwonge","Wiska","Tionge","Kazembe","Nkhata",
            "Chinyama","Chikondi","Nkhumbula","Mphatso","Loveness","Chimwemwe","Nyasa",
            "Martha","Adina","Beatrice","Caroline","Doris","Eunice",
            "Nthanda", "Masozi", "Kumbukani",
            "Masozi"
        ],
        "surnames": [
            "Chirwa","Kaunda","Mbewe","Phiri","Mwale","Mthokozisi","Nkhata","Mphande",
            "Kondowe","Mvula","Chibesa","Chitundu","Mwenda","Kafwafwa","Mbewe","Mhonza",
            "Bandawe", "Beza", "Chavula", "Chihana", "Chirambo", "Gondwe", "Gumbi", "Gunde", "Harawa",
            "Thindwa", "Theu", "Nyirongo", "Nyirenda", "Nyasulu", "Munthali", "Mkochi",
            "Penjani", "Sekani"
        ]
    },

    "Nsenga_Senga": {
        "male": [
            "Chitambo","Mwila","Bwalya","Chomba","Sikota","Chikusu","Mwenda","Kaputu",
            "Kaunda","Kapembwa","Mulenga","Mumba","Chansa","Kasonde","Kapala","Ambrose",
            "Bernard","Clinton","Douglas","Ephraim",
            "Chapansi", "Chawanzi", "Chikatizyo",
            "Tibalenji"
        ],
        "female": [
            "Nangoma","Sikazwe","Nsefu","Chileshe","Nkomo","Mupeta","Nashinga","Munyonyo",
            "Nawa","Mpipe","Chifundo","Namwila","Mukula","Chipo","Noland","Agnes",
            "Beatrice","Cecilia","Dinah",
            "Ngoza", "Nkonde", "Lumbwe",
            "Nyawa", "Misozi", "Matongwe", "Tilabilenji", "Ngoza", "Nkonde", "Lumbwe"
        ],
        "surnames": [
            "Sikazwe","Banda","Mbewe","Phiri","Mumba","Kaunda","Kasesela","Nkomo",
            "Kapembwa","Chansa","Chomba","Chilangwa","Kaputo","Mushota","Mufuka","Tembo",
            "Mthethwa", "Gasa", "Mbatha", "Ngwenya", "Dlamini",
            "Chapansi", "Chawanzi", "Mthethwa", "Gasa", "Mbatha", "Ngwenya", "Dlamini", "Chapansi", "Chawanzi"
        ]
    }
}

# Flat list of very common Zambian surnames to sample more realistically (based on public frequency data)
very_common_surnames = [
    "Phiri","Banda","Mulenga","Zulu","Musonda","Tembo","Mwale","Lungu","Sakala","Daka",
    "Bwalya","Mbewe","Mumba","Mwape","Kunda","Nyirenda","Chanda","Mwila","Zimba","Chibale",
    "Kaunda","Kapembwa","Chomba","Chileshe","Kanyama","Kapala","Kaponda","Mupunga","Simbao",
    "Ngoma","Kashimoto","Katongo","Nkomo","Munyama","Kaponda","Kapena","Kapindi",
    "Gondwe", "Kabunda", "Kabwe", "Kapambwe", "Kaseba", "Lubinda", "Mwansa", "Nkhata",
    "Nyirongo", "Sichone", "Simukonda", "Sinyangwe",
    "Chama", "Gondwe", "Kabwe", "Kapambwe", "Kaseba"
]

# Optional cities and extra pools
cities = [
    "Lusaka","Ndola","Kitwe","Livingstone","Chingola","Kabwe","Solwezi",
    "Mufulira","Kasama","Chipata","Mansa","Chililabombwe","Mazabuka","Zambezi","Sesheke",
    "Siavonga","Chibombo","Lukulu","Mwinilunga"
]

middle_name_parts = ["", "K.", "M.", "T.", "N.", "A.", "L.", "S.", "J.", "E."]

genders = ["M", "F", "X"]  # include non-binary 'X' option

# Helper functions
def random_birthdate(start_year=1940, end_year=2015):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    delta = end - start
    rand_days = random.randint(0, delta.days)
    return (start + timedelta(days=rand_days)).date().isoformat()

def generate_numeric_combos(dob_iso):
    # Provide multiple patterns derived from DOB and random numbers
    ymd = dob_iso.replace("-", "")
    ddmm = dob_iso[8:10] + dob_iso[5:7]   # DDMM
    rnum = random.randint(0, 999999)
    phone_like = f"26{random.randint(90, 99)}{random.randint(1000000,9999999)}"  # Zambia-ish mobile prefix
    combos = [
        ymd,
        ddmm + str(random.randint(10,99)),
        str(rnum).zfill(6),
        phone_like,
        ymd + str(random.randint(10,999)),
        f"{random.choice(very_common_surnames)}{random.randint(10,9999)}"
    ]
    return str(random.choice(combos))

# Build text file
with open(OUTPUT_FILE, mode="w", newline="", encoding="utf-8") as f:

    tribe_keys = list(tribes.keys())
    for i in range(1, NUM_ROWS + 1):
        tribe = random.choice(tribe_keys)
        gender = random.choices(genders, weights=[0.48,0.48,0.04])[0]

        pool = tribes[tribe]
        # pick first name from the gendered pool; for 'X' pick randomly from either list
        if gender == "M":
            first = random.choice(pool["male"])
        elif gender == "F":
            first = random.choice(pool["female"])
        else:
            first = random.choice(pool[random.choice(["male","female"])])

        # 40% chance to pick a very common surname to increase realistic frequency
        if random.random() < 0.40:
            last = random.choice(very_common_surnames)
        else:
            last = random.choice(pool["surnames"])

        middle = random.choice(middle_name_parts)
        birthdate = random_birthdate(1940, 2015)
        birth_ymd = birthdate.replace("-", "")
        city = random.choice(cities)
        numeric_combo = generate_numeric_combos(birthdate)

        # Build full name
        if middle:
            full_name = f"{first} {middle} {last}"
        else:
            full_name = f"{first} {last}"

        # Generate combinations like rockyou.txt (name + birthday parts, name + numbers, etc.)
        combinations = [
            first.lower() + birth_ymd,
            first.lower() + birth_ymd[:4],
            first.lower() + birth_ymd[4:8],
            last.lower() + birth_ymd,
            last.lower() + birth_ymd[:4],
            last.lower() + birth_ymd[4:8],
            birth_ymd + first.lower(),
            birth_ymd + last.lower(),
            first.lower() + str(numeric_combo),
            last.lower() + str(numeric_combo),
            str(numeric_combo) + first.lower(),
            str(numeric_combo) + last.lower(),
            first.lower() + "123",
            first.lower() + "1234",
            first.lower() + "12345",
            last.lower() + "123",
            last.lower() + "1234",
            last.lower() + "12345",
            full_name.lower().replace(" ", "") + birth_ymd[:4],
            full_name.lower().replace(" ", "") + birth_ymd[4:],
        ]

        # Write unique combinations to file
        for comb in set(combinations):
            f.write(comb + "\n")

print(f"Done — fictional wordlist written to: {OUTPUT_FILE}")