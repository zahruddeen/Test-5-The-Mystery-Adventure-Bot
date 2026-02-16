import time
import random
import sys

# ANSI Color codes untuk warna output
class Colors:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    GOLD = '\033[93m'  # Yellow
    GREEN = '\033[92m'
    RED = '\033[91m'
    CYAN = '\033[96m'
    MAGENTA = '\033[95m'
    BLUE = '\033[94m'
    WHITE = '\033[97m'

def print_colored(text, color=Colors.WHITE):
    """Print colored text"""
    print(f"{color}{text}{Colors.RESET}")

def speak(text, delay=0.3, color=Colors.WHITE):
    """Display text with typing effect"""
    for line in str(text).split("\n"):
        print_colored(line, color)
        time.sleep(delay)

CROWN = r"""
       .-=========-.
       \'-======-'/
       _|   .=.   |_
     ((|  {{1}}  |))
       \|   /|\   |/
        \__ '`' __/
          _`) (`_
        _/_______\_
       /___________\
"""

SKULL = r"""
       .-''''-.
      /  .--.  \
     /  /    \  \
     |  |    |  |
     |  |.-""-.|
    ///`.::::.`\
   ||| ::/  \:: ;
   ||; ::::::: ;
    \\\'::::::'/
     `=':-..-'`
"""

BOOK = r"""
     ╔═══════════════╗
     ║ 📖 GRIMOIRE   ║
     ║    LORITH     ║
     ║ ✨ Sakti ✨  ║
     ╚═══════════════╝
"""

def display_stats(nyawa, gold, kemajuan):
    """Display player stats"""
    print_colored(f"\n❤️  Nyawa: {nyawa} | 💰 Gold: {gold} | 📍 Kemajuan: {kemajuan}", Colors.CYAN)
    print()

def kurang_nyawa(nyawa, amount=5):
    """Reduce player health"""
    nyawa -= amount
    speak(f"💥 Bahaya! Nyawa -{amount}. Sisa nyawa: {nyawa}", color=Colors.RED)
    return nyawa

def tambah_gold(gold, amount, reason=""):
    """Add gold to player"""
    gold += amount
    if reason:
        speak(f"✨ +{amount} Gold ({reason}). Total: {gold}", color=Colors.GOLD)
    else:
        speak(f"✨ +{amount} Gold. Total: {gold}", color=Colors.GOLD)
    return gold

def get_choice(options_dict, max_attempts=3):
    """Get valid player choice from options"""
    attempts = 0
    while attempts < max_attempts:
        try:
            print()
            for key, value in options_dict.items():
                print_colored(f"  {key}. {value}", Colors.MAGENTA)
            choice = input(f"\n👉 Pilih opsi mu ({list(options_dict.keys())[0]}-{list(options_dict.keys())[-1]}): ").strip().upper()
            
            if choice in options_dict:
                return choice
            else:
                attempts += 1
                if attempts < max_attempts:
                    speak(f"⚠️  Pilihan tidak valid. Coba lagi. ({max_attempts - attempts} kesempatan tersisa)", color=Colors.RED)
        except:
            attempts += 1
    
    # Default ke pilihan pertama jika habis kesempatan
    return list(options_dict.keys())[0]

def side_quest_pencuri(nyawa, gold):
    """Side quest: bertemu pencuri di perjalanan"""
    print_colored("\n" + "="*60, Colors.MAGENTA)
    speak("⚔️ SIDE QUEST: Perampok Jalan Gelap", color=Colors.MAGENTA)
    print_colored("="*60, Colors.MAGENTA)
    
    speak("Saat berjalan, kau mendengar suara mencurigakan dari semak-semak...")
    speak("Seorang pencuri keluar dengan pedang berkecil-kecilan.", color=Colors.RED)
    speak("'Hei, Anda punya uang yang bagus!' dia berteriak.")
    
    options = {
        'A': '⚔️ Lawan pencuri',
        'B': '💬 Ajak negosiasi',
        'C': '🏃 Lari dari sini'
    }
    
    pilihan = get_choice(options)
    
    if pilihan == 'A':
        speak("Kau melawan pencuri dengan berani...")
        if random.random() < 0.6:
            speak("✅ Kau memenangkan pertarungan! Pencuri itu melarikan diri.", color=Colors.GREEN)
            gold = tambah_gold(gold, 50, "Harta rampasan pencuri")
        else:
            speak("❌ Kau terluka dalam pertarungan.", color=Colors.RED)
            nyawa = kurang_nyawa(nyawa, 10)
    
    elif pilihan == 'B':
        speak("Kau mencoba bernegosiasi dengan pencuri...")
        if random.random() < 0.5:
            speak("✅ Pencuri itu mengakui keberanian mu dan menjadi temanmu!", color=Colors.GREEN)
            speak("Dia memberikan info tentang rute yang lebih aman ke reruntuhan.")
            gold = tambah_gold(gold, 25, "Hadiah dari bekas musuh")
        else:
            speak("❌ Negosiasi gagal! Pencuri itu menyerang.", color=Colors.RED)
            nyawa = kurang_nyawa(nyawa, 15)
    
    elif pilihan == 'C':
        speak("Kau berlari secepat mungkin...")
        if random.random() < 0.7:
            speak("✅ Kamu berhasil lolos dengan aman.", color=Colors.GREEN)
        else:
            speak("❌ Pencuri mengejarmu. Kau tergores pedangnya.", color=Colors.RED)
            nyawa = kurang_nyawa(nyawa, 8)
    
    return nyawa, gold

def side_quest_sage(nyawa, gold, luck):
    """Side quest: bertemu sage yang memberikan nasihat"""
    print_colored("\n" + "="*60, Colors.CYAN)
    speak("✨ SIDE QUEST: Pertemu Sage Misteri", color=Colors.CYAN)
    print_colored("="*60, Colors.CYAN)
    
    speak("Kau menemukan seorang pertapa tua duduk di bawah pohon kuno.")
    speak("'Halo, petualang. Aku melihat cahaya di dalam dirimu.'", color=Colors.CYAN)
    speak("Sage ini ternyata mengerti tentang Grimoire Lorith.")
    
    options = {
        'A': '❓ Tanya tentang Grimoire',
        'B': '💝 Berikan gold untuk nasihat',
        'C': '🚶 Lanjut perjalanan'
    }
    
    pilihan = get_choice(options)
    
    if pilihan == 'A':
        speak("Kau bertanya: 'Apa yang membuat buku ini begitu penting?'", color=Colors.WHITE)
        speak("Sage memberi tahu rahasia Grimoire:", color=Colors.CYAN)
        speak("'Penjaga buku itu adalah arwah yang sendirian. Dia hanya ingin didengar.'", color=Colors.CYAN)
        luck += 0.15
        speak("✨ Keberuntunganmu meningkat berkat pengetahuan ini!", color=Colors.GREEN)
    
    elif pilihan == 'B':
        if gold >= 20:
            speak("Kau memberikan 20 gold kepada Sage...", color=Colors.GOLD)
            gold -= 20
            speak("Sage tersenyum dan memberikan ramuan ajaib.", color=Colors.CYAN)
            speak("✅ Sekarang nyawamu akan lebih tahan!", color=Colors.GREEN)
            nyawa = min(nyawa + 15, 100)
            speak(f"❤️  Nyawa meningkat menjadi {nyawa}", color=Colors.GREEN)
        else:
            speak("Kau tidak punya cukup gold. Sage memahami dan memberikan petunjuk rahasia.", color=Colors.RED)
            luck += 0.1
    
    elif pilihan == 'C':
        speak("Sage mengangguk dengan bijak. 'Semoga perjalananmu beruntung.'", color=Colors.CYAN)
    
    return nyawa, gold, luck

def ruang_harta_karun(nyawa, gold):
    """Secret chamber dengan pilihan tentang harta karun"""
    print_colored("\n" + "="*60, Colors.GOLD)
    speak("💎 RUANG HARTA KARUN TERSEMBUNYI", color=Colors.GOLD)
    print_colored("="*60, Colors.GOLD)
    
    speak("Di sudut gua, kau menemukan ruang tersembunyi berkilau harta karun!")
    speak("Ada tiga pilihan harta yang dilihat:", color=Colors.GOLD)
    
    options = {
        'A': '👑 Mahkota Emas Berat',
        'B': '💎 Berlian Kecil Berharga',
        'C': '🗝️ Kunci Perak Aneh'
    }
    
    pilihan = get_choice(options)
    
    if pilihan == 'A':
        speak("Kau mengambil mahkota emas yang berat.", color=Colors.GOLD)
        speak("Ruang gemetar dan plafon jatuh. Kau terluka! Nyawa -10", color=Colors.RED)
        gold = tambah_gold(gold, 100, "Mahkota Emas")
        nyawa = kurang_nyawa(nyawa, 10)
    
    elif pilihan == 'B':
        speak("Kau mengambil berlian kecil yang indah.", color=Colors.GOLD)
        speak("✅ Tidak ada perangkap! Kau aman.", color=Colors.GREEN)
        gold = tambah_gold(gold, 75, "Berlian Kecil")
    
    elif pilihan == 'C':
        speak("Kau mengambil kunci perak yang aneh.", color=Colors.GOLD)
        speak("Kunci ini bersinar dengan cahaya magis...", color=Colors.CYAN)
        speak("✨ Ini akan berguna di akhir petualangan!", color=Colors.CYAN)
        gold = tambah_gold(gold, 50, "Kunci Misterius")
    
    return nyawa, gold

def game_utama():
    while True:
        nyawa = 100
        gold = 10
        luck = 0.0
        kemajuan = "Awal"
        side_quests_done = []
        
        print_colored("\n" + "="*60, Colors.BOLD)
        print_colored("🎭 SELAMAT DATANG DI MYSTERY ADVENTURE BOT 🎭", Colors.BOLD)
        print_colored("Petualangan Bergaya Dungeon & Dragons", Colors.CYAN)
        print_colored("="*60, Colors.BOLD)
        
        speak("\n📖 Dalam dunia penuh misteri dan bahaya,", color=Colors.CYAN)
        speak("kamu akan menjadi seorang petualang berani...", color=Colors.CYAN)
        
        nama = input("\n👤 Siapa namamu, petualang? ").strip()
        if not nama:
            nama = "Petualang Anonim"
        
        speak(f"\n✨ Selamat datang, {nama}!", color=Colors.GREEN)
        
        # Intro di tavern
        speak("\n📍 Lokasi: Tavern Malam Gelap", color=Colors.MAGENTA)
        speak("🌙 Di sebuah tavern redup yang penuh dengan asap minuman keras,", color=Colors.WHITE)
        speak(f"kau, {nama}, duduk di bangku kayu usang ketika\nseorang profesor berhenti di hadapanmu.", color=Colors.WHITE)
        speak("\n'Salam, petualang. Nama saya Profesor Elara.' 🎓", color=Colors.CYAN)
        speak("'Aku membutuhkan bantuan mu untuk misi yang sangat penting...'", color=Colors.CYAN)
        speak("'Ada sebuah buku sakti bernama Grimoire Lorith yang tersembunyi\ndi reruntuhan berbahaya di Timur.'", color=Colors.CYAN)
        speak("'Buku itu tidak hanya berisi pengetahuan, tapi juga kekuatan magis yang dahsyat!'", color=Colors.RED)
        
        # Pilihan pertama: Menerima misi
        options = {
            'A': '✅ Menerima misi (mencari Grimoire Lorith)',
            'B': '❓ Pertanyaan ke Profesor tentang buku itu',
            'C': '🤐 Menolak dan tetap minum',
            'D': '🎭 Pertanyaan tentang bayaran/reward'
        }
        
        pilihan = get_choice(options)
        print()
        
        if pilihan == 'B':
            speak("Kau bertanya: 'Apa yang membuat buku ini begitu penting?'", color=Colors.WHITE)
            speak("Profesor Elara tersenyum: 'Buku itu bisa mengubah takdir dunia.'", color=Colors.CYAN)
            speak("'Namun dalam tangan yang salah, ia bisa menjadi kehancuran.'", color=Colors.RED)
            speak("'Itu sebabnya hanya petualang berani yang bisa mengambilnya.'", color=Colors.CYAN)
            luck += 0.1
            speak("✨ Kamu mendapat insight! Luck +0.1", color=Colors.GREEN)
            
            # Tanya lagi
            options2 = {
                'A': '✅ Setuju mengambil misi',
                'C': '❌ Menolak',
                'D': '💰 Tanya bayaran'
            }
            pilihan = get_choice(options2)
        
        if pilihan == 'D':
            speak("Kau bertanya: 'Berapa bayaran untuk misi ini?'", color=Colors.WHITE)
            speak("Profesor Elara mengeluarkan dompet emas: 'Aku akan memberikan 500 gold!'", color=Colors.GOLD)
            speak("Mata profesormu berbisik sesuatu... ada lebih dari itu.", color=Colors.CYAN)
            gold = tambah_gold(gold, 50, "Uang muka dari Profesor")
            
            # Tanya lagi
            options2 = {
                'A': '✅ Setuju mengambil misi',
                'C': '❌ Menolak',
            }
            pilihan = get_choice(options2)
        
        if pilihan != 'A':
            speak("\n❌ Profesor Elara tersenyum sedih...", color=Colors.RED)
            speak("'Sayang. Jika kau berubah pikiran, cari aku di tavern ini lagi.'", color=Colors.CYAN)
            speak("Dan dia hilang ke dalam bayangan tavern.", color=Colors.MAGENTA)
            
            speak("\n⏳ Petualanganmu berakhir sebelum dimulai...", color=Colors.RED)
            speak("Kau hanya tinggal di tavern, bermain kartu dan minum ale.", color=Colors.MAGENTA)
            speak(SKULL)
            
            if input("\n🎲 Main lagi? (y/n): ").strip().lower() == 'y':
                continue
            else:
                speak("\n👋 Terima kasih telah bermain! Sampai jumpa, {}.".format(nama), color=Colors.CYAN)
                break
        
        # Terima misi
        speak("\n✅ Kau menerima misi! Grimoire Lorith menanti...", color=Colors.GREEN)
        speak("Profesor Elara menunjukkan peta kuno kepada mu dengan jari bergetar.", color=Colors.WHITE)
        kemajuan = "Menerima Misi"
        display_stats(nyawa, gold, kemajuan)
        
        # Pemilihan jalan keluar tavern
        speak("\n🛣️  MEMILIH RUTE PERJALANAN", color=Colors.MAGENTA)
        speak("Peta menunjukkan tiga rute menuju reruntuhan Grimoire Lorith:", color=Colors.WHITE)
        
        options = {
            'A': '🌲 Jalan Hutan Bayangan (berbahaya tapi banyak sumber daya)',
            'B': '⛰️  Jalur Gunung Gersang (aman tapi melelahkan)',
            'C': '🌊 Rute Pantai Gelap (tidak jelas di peta, penuh misteri)'
        }
        
        jalan = get_choice(options)
        
        # Event selama perjalanan berdasarkan jalan yang dipilih
        if jalan == 'A':
            speak("\n🌲 Kau memilih Jalan Hutan Bayangan...", color=Colors.GREEN)
            speak("Pohon-pohon merunduk menyeramkan. Suara aneh bergema di malam hari.", color=Colors.WHITE)
            kemajuan = "Hutan Bayangan"
            
            # Side quest random
            if random.random() < 0.6:
                nyawa, gold = side_quest_pencuri(nyawa, gold)
                side_quests_done.append("Pencuri")
            
            # Main choice di hutan
            if random.random() < 0.5:
                speak("Sebuah gerombolan serigala menghadang jalan!", color=Colors.RED)
                options_serigala = {
                    'A': '⚔️ Berkelahi dengan serigala',
                    'B': '🔥 Nyalakan api untuk mengusir mereka',
                    'C': '🏃 Berlari secepat mungkin'
                }
                
                pilihan_serigala = get_choice(options_serigala)
                
                if pilihan_serigala == 'A':
                    if random.random() < 0.4 + luck:
                        speak("✅ Kau berhasil mengusir para serigala dengan keahlian bertarung!", color=Colors.GREEN)
                        gold = tambah_gold(gold, 30, "Peluru bulu serigala (bisa dijual)")
                    else:
                        speak("❌ Serigala itu menyerangmu dengan ganas!", color=Colors.RED)
                        nyawa = kurang_nyawa(nyawa, 20)
                
                elif pilihan_serigala == 'B':
                    speak("✅ Serigala-serigala takut pada api dan menghindar!", color=Colors.GREEN)
                    luck += 0.15
                
                elif pilihan_serigala == 'C':
                    if random.random() < 0.7:
                        speak("✅ Kau berhasil lolos dari serigala.", color=Colors.GREEN)
                    else:
                        speak("❌ Serigala mengejar dan menggoresku!", color=Colors.RED)
                        nyawa = kurang_nyawa(nyawa, 10)
            
            else:
                speak("Keberuntunganmu bagus! Kau menemukan ramuan langka di bawah akar pohon.", color=Colors.GREEN)
                gold = tambah_gold(gold, 40, "Ramuan Hutan (dijual)")
                luck += 0.2
                speak("✨ Keberuntunganmu meningkat!", color=Colors.CYAN)
        
        elif jalan == 'B':
            speak("\n⛰️  Kau memilih Jalur Gunung Gersang...", color=Colors.GREEN)
            speak("Bebatuan rontok berbahaya. Udara tipis dan dingin menembus tubuhmu.", color=Colors.WHITE)
            kemajuan = "Gunung Gersang"
            
            # Side quest sage
            if random.random() < 0.5:
                nyawa, gold, luck = side_quest_sage(nyawa, gold, luck)
                side_quests_done.append("Sage")
            
            # Main choice di gunung
            if random.random() < 0.4:
                speak("Sebuah longsor kecil terjadi di depanmu!", color=Colors.RED)
                options_longsor = {
                    'A': '🏃 Lari dari tempat longsor',
                    'B': '🛡️ Lindungi diri dengan batu besar',
                    'C': '🔗 Coba bergantung pada tali'
                }
                
                pilihan_longsor = get_choice(options_longsor)
                
                if pilihan_longsor == 'A':
                    if random.random() < 0.6:
                        speak("✅ Kau berlari dengan cepat dan aman!", color=Colors.GREEN)
                    else:
                        speak("❌ Batu jatuh mengenaimu!", color=Colors.RED)
                        nyawa = kurang_nyawa(nyawa, 15)
                
                elif pilihan_longsor == 'B':
                    nyawa = kurang_nyawa(nyawa, 8)
                    speak("Kau tertimpa beberapa batu tapi bertahan.", color=Colors.YELLOW)
                
                elif pilihan_longsor == 'C':
                    if random.random() < 0.5 + luck:
                        speak("✅ Tali menahan dan kau selamat!", color=Colors.GREEN)
                    else:
                        speak("❌ Tali putus! Kau jatuh beberapa meter.", color=Colors.RED)
                        nyawa = kurang_nyawa(nyawa, 18)
            
            else:
                speak("Keberuntunganmu luar biasa! Kau menemukan jalan rahasia yang memendekkan perjalanan.", color=Colors.GREEN)
                gold = tambah_gold(gold, 25, "Sisa makanan petualang tua")
                luck += 0.15
        
        else:  # Jalan C - Pantai Gelap
            speak("\n🌊 Kau memilih Rute Pantai Gelap (PILIHAN BERANI)...", color=Colors.GREEN)
            speak("Pantai gelap dengan ombak yang mengaum menakutkan. Misteri melingkupi.", color=Colors.WHITE)
            kemajuan = "Pantai Gelap"
            
            # Special event di pantai
            speak("\nDi pantai, kau menemukan seorang makhluk aneh bersinar!", color=Colors.CYAN)
            options_makhluk = {
                'A': '💬 Bicara dengan makhluk itu',
                'B': '⚔️ Serang makhluk itu',
                'C': '🏃 Hindari dan lanjut jalan'
            }
            
            pilihan_makhluk = get_choice(options_makhluk)
            
            if pilihan_makhluk == 'A':
                speak("'Salam, petualang! Aku dewa laut yang kesepian,' katanya.", color=Colors.CYAN)
                speak("Dewa itu menawarkan bantuan dalam mencari Grimoire.", color=Colors.CYAN)
                gold = tambah_gold(gold, 100, "Hadiah dari Dewa Laut")
                luck += 0.25
                speak("✨ Keberuntunganmu meningkat drastis!", color=Colors.GREEN)
            
            elif pilihan_makhluk == 'B':
                speak("Makhluk itu berubah bentuk dan menyerangmu dengan ganas!", color=Colors.RED)
                nyawa = kurang_nyawa(nyawa, 25)
                speak("Tapi kau berhasil lolos...", color=Colors.YELLOW)
            
            else:
                speak("Kau menghindari makhluk itu dan lanjut perjalanan dengan tenang.", color=Colors.GREEN)
        
        # Health check
        if nyawa <= 0:
            speak("\n💀 Nyawamu habis dalam perjalanan. Petualangan berakhir.", color=Colors.RED)
            speak(SKULL)
            display_stats(nyawa, gold, kemajuan)
            
            if input("\n🎲 Main lagi? (y/n): ").strip().lower() == 'y':
                continue
            else:
                break
        
        display_stats(nyawa, gold, kemajuan)
        
        # JEMBATAN RAPUH - Checkpoint penting
        speak("\n" + "="*60, Colors.MAGENTA)
        speak("🌉 JEMBATAN RAPUH - CHECKPOINT PENTING", color=Colors.MAGENTA)
        print_colored("="*60, Colors.MAGENTA)
        
        speak("Peta menunjukkan jembatan antiqued yang menjadi gerbang ke reruntuhan.", color=Colors.WHITE)
        speak("Jembatan ini rapuh... langkah yang salah bisa berakibat fatal.", color=Colors.RED)
        
        options_jembatan = {
            'A': '🏃 Berlari cepat melintasinya',
            'B': '👣 Melangkah perlahan dan hati-hati',
            'C': '🔍 Memeriksa jembatan terlebih dahulu',
            'D': '🪢 Mencoba mencari jalan alternatif'
        }
        
        pilihan_jembatan = get_choice(options_jembatan)
        
        if pilihan_jembatan == 'A':
            speak("Kau berlari cepat di atas jembatan yang bergoyang...", color=Colors.WHITE)
            if random.random() < 0.5 + luck:
                speak("✅ Kau mencapai sisi lain dengan selamat!", color=Colors.GREEN)
            else:
                speak("❌ Jembatan banyak yang rusak! Kau terhuyung melalui lubang!", color=Colors.RED)
                nyawa = kurang_nyawa(nyawa, 20)
        
        elif pilihan_jembatan == 'B':
            speak("Kau melangkah perlahan, memeriksa setiap papan kayu...", color=Colors.WHITE)
            speak("✅ Cara yang bijak! Kau berhasil menyeberang dengan aman.", color=Colors.GREEN)
            speak("⏳ Waktu terbuang sedikit, tapi nyawamu selamat.", color=Colors.YELLOW)
        
        elif pilihan_jembatan == 'C':
            speak("Kau memeriksa jembatan dengan teliti...", color=Colors.WHITE)
            if random.random() < 0.6:
                speak("✅ Kau menemukan jalur yang paling aman!", color=Colors.GREEN)
                speak("Kau menyeberang tanpa masalah.", color=Colors.GREEN)
            else:
                speak("❌ Saat memeriksa, jembatan yang rapuh itu tiba-tiba runtuh!", color=Colors.RED)
                nyawa = kurang_nyawa(nyawa, 15)
                speak("Tapi kau berhasil melompat ke sisi lain.", color=Colors.YELLOW)
        
        else:  # Cari alternatif
            if random.random() < 0.6:
                speak("Kau menemukan gua rahasia di bawah jembatan!", color=Colors.CYAN)
                nyawa, gold = ruang_harta_karun(nyawa, gold)
                speak("✅ Setelah mengambil harta, gua menuntun ke reruntuhan langsung!", color=Colors.GREEN)
            else:
                speak("❌ Tidak ada alternatif. Kau terpaksa melewati jembatan rapuh.", color=Colors.RED)
                if random.random() < 0.4:
                    nyawa = kurang_nyawa(nyawa, 12)
                else:
                    speak("✅ Dengan keberuntungan, kau aman!", color=Colors.GREEN)
        
        # Health check
        if nyawa <= 0:
            speak("\n💀 Nyawamu habis. Game Over.", color=Colors.RED)
            speak(SKULL)
            display_stats(nyawa, gold, kemajuan)
            
            if input("\n🎲 Main lagi? (y/n): ").strip().lower() == 'y':
                continue
            else:
                break
        
        display_stats(nyawa, gold, kemajuan)
        kemajuan = "Masuk Reruntuhan"
        
        # RERUNTUHAN - Penjaga spesial
        speak("\n" + "="*60, Colors.RED)
        speak("🏛️  RERUNTUHAN LORITH - GERBANG TERAKHIR", color=Colors.RED)
        print_colored("="*60, Colors.RED)
        
        speak("Di depan mu terbentang reruntuhan tua yang penuh dengan energi magis.", color=Colors.WHITE)
        speak("Batu batu berkilauan seperti bintang. Di dalam mu mendengar bisikan lembut.", color=Colors.MAGENTA)
        speak("\n👻 Tiba-tiba, seorang spektral muncul! Wujudnya menyeramkan tapi terlihat sedih.", color=Colors.RED)
        speak("'Siapa... siapakah kau yang berani datang ke tempat ini?'", color=Colors.RED)
        speak("'Aku adalah penjaga Grimoire Lorith... sendirian selama berabad-abad.'", color=Colors.MAGENTA)
        
        options_penjaga = {
            'A': '💬 Dengarkan ceritanya dengan empati',
            'B': '⚔️ Lawan spektral itu',
            'C': '🎭 Coba tipu atau manipulasi',
            'D': '📖 Tunjukkan yang kau tahu tentang buku itu'
        }
        
        pilihan_penjaga = get_choice(options_penjaga)
        
        if pilihan_penjaga == 'A':
            speak("\nKau duduk dan mendengarkan cerita penjaga dengan sungguh-sungguh.", color=Colors.WHITE)
            speak("Spektral itu cerita tentang kesepian, kehilangan, dan tugas abadi.", color=Colors.MAGENTA)
            speak("Perlahan-lahan, air mata magis jatuh dari wajahnya.", color=Colors.MAGENTA)
            speak("\n'Kau... kau adalah orang pertama yang benar-benar mendengarkan aku.'", color=Colors.CYAN)
            speak("'Mungkin saatnya aku berhenti berjaga dan beristirahat.'", color=Colors.CYAN)
            success = True
            speak("\n✅ SUKSES! Spektral itu mengizinkan mu masuk dengan damai!", color=Colors.GREEN)
        
        elif pilihan_penjaga == 'B':
            speak("Kau mengambil senjata dan melawan spektral dengan sengit!", color=Colors.RED)
            if random.random() < (0.5 + luck/2):
                speak("⚔️ Pertarungan brutal! Tapi keberuntunganmu membantumu menang!", color=Colors.GREEN)
                speak("✅ Spektral itu melemah dan akhirnya tunduk.", color=Colors.GREEN)
                success = True
                nyawa = kurang_nyawa(nyawa, 15)
            else:
                speak("❌ Spektral itu sangat kuat! Serangannya menimpa hardikmu!", color=Colors.RED)
                nyawa = kurang_nyawa(nyawa, 30)
                success = random.random() < 0.35
        
        elif pilihan_penjaga == 'C':
            speak("Kau mencoba memanipulasi spektral dengan berbagai strategi...", color=Colors.WHITE)
            if random.random() < (0.4 + luck):
                speak("✅ Spektral itu tertipu dan mengizinkan mu!", color=Colors.GREEN)
                success = True
            else:
                speak("❌ Spektral menyadari tipu mu dan marah besar!", color=Colors.RED)
                nyawa = kurang_nyawa(nyawa, 25)
                success = False
        
        else:  # Pilihan D - Tunjukkan pengetahuan
            speak("\nKau bertanya: 'Aku tahu bahwa Grimoire Lorith adalah buku pengetahuan,", color=Colors.WHITE)
            speak("bukan senjata. Aku datang untuk melindunginya, bukan menguasainya.'", color=Colors.WHITE)
            speak("\n✨ Spektral itu bersinar terang dengan cahaya hangat.", color=Colors.CYAN)
            speak("'Kau... kau benar-benar memahami! Akhirnya!'", color=Colors.CYAN)
            speak("'Seseorang yang bisa aku percaya untuk menjaga buku ini.'", color=Colors.CYAN)
            speak("\n✅ SUKSES SEMPURNA! Penjaga itu menganggap mu layak!", color=Colors.GREEN)
            success = True
            gold = tambah_gold(gold, 100, "Bonus dari Penjaga karena kebijaksanaan")
        
        # Health check setelah pertarungan
        if not success:
            speak("\n❌ Spektral itu menyerang dengan semua kekuatannya!", color=Colors.RED)
            nyawa = kurang_nyawa(nyawa, 20)
            success = nyawa > 0
        
        if nyawa <= 0:
            speak("\n💀 Nyawamu telah habis. Spektral penjaga menjadi sedih.", color=Colors.RED)
            speak(SKULL)
            display_stats(nyawa, gold, kemajuan)
            
            if input("\n🎲 Main lagi? (y/n): ").strip().lower() == 'y':
                continue
            else:
                break
        
        display_stats(nyawa, gold, kemajuan)
        
        # Pemilihan akhir - Ambil Grimoire
        if success:
            kemajuan = "Menemukan Grimoire"
            
            speak("\n" + "="*60, Colors.GOLD)
            speak("📖 RUANG DALAM - GRIMOIRE LORITH", color=Colors.GOLD)
            print_colored("="*60, Colors.GOLD)
            
            speak("Spektral membukakan pintu ke ruang paling dalam reruntuhan.", color=Colors.WHITE)
            speak("Di tengah ruang cahaya magis bersinar dari pedestal batu.", color=Colors.CYAN)
            speak("\nDi sana... Grimoire Lorith! Buku sakti yang telah lama dicari!", color=Colors.GOLD)
            speak("Halamannya berkelip seperti bintang. Energi magis memancar keluar.", color=Colors.MAGENTA)
            
            speak("\n🤔 Sebelum kau mengambilnya, spektral berkata:", color=Colors.MAGENTA)
            speak("'Buku ini memiliki dua sisi takdir untuk dunia.'", color=Colors.MAGENTA)
            speak("'Apa yang akan kau lakukan dengannya?'", color=Colors.MAGENTA)
            
            options_grimoire = {
                'A': '🤝 Bawa ke Profesor Elara seperti yang dijanjikan',
                'B': '🔥 Hancurkan buku untuk mencegah keburukan',
                'C': '📚 Pelajari dan gunakan kekuatannya sendiri',
                'D': '🏛️ Serahkan ke perpustakaan kuno untuk dilestarikan'
            }
            
            pilihan_akhir = get_choice(options_grimoire)
            
            speak("\n" + "="*60, Colors.BOLD)
            
            if pilihan_akhir == 'A':
                speak("✅ ENDING: JANJI DITEPATI", color=Colors.GREEN)
                print_colored("="*60, Colors.BOLD)
                speak("\nKau membawa Grimoire Lorith kembali ke Profesor Elara.", color=Colors.WHITE)
                speak("Matanya berbinar dengan apresiasi. 'Kau telah berhasil!'", color=Colors.GREEN)
                speak("Profesor memberikan hadiah 500 gold seperti yang dijanjikan.", color=Colors.GOLD)
                gold = tambah_gold(gold, 500, "Hadiah dari Profesor Elara")
                speak(f"\n🎊 KEMENANGAN! {nama} adalah petualang sejati yang dapat dipercaya!", color=Colors.GREEN)
                speak(f"Gold akhir: {gold} | Nyawa: {nyawa}", color=Colors.GOLD)
            
            elif pilihan_akhir == 'B':
                speak("✅ ENDING: PENYELAMAT DUNIA", color=Colors.MAGENTA)
                print_colored("="*60, Colors.BOLD)
                speak("\nKau menghancurkan Grimoire dengan kekuatan murni mu!", color=Colors.RED)
                speak("Buku itu meledak dalam cahaya magis yang membutakan.", color=Colors.YELLOW)
                speak("Energi negatif yang terkandung di dalamnya lenyap selamanya.", color=Colors.RED)
                speak(f"\n⚡ Sebuah ledakan magis menunjukkan bahwa dunia telah diselamatkan!", color=Colors.GREEN)
                speak("Profesor Elara mempelajari kejadian ini dan kagum pada keberanianmu.", color=Colors.CYAN)
                gold = tambah_gold(gold, 300, "Bonus penyelamat dunia")
                speak(f"\n🌟 ENDING: Kau adalah legenda! {nama} yang mengorbankan harta untuk dunia!", color=Colors.GREEN)
            
            elif pilihan_akhir == 'C':
                speak("✅ ENDING: PENYIHIR BARU", color=Colors.MAGENTA)
                print_colored("="*60, Colors.BOLD)
                speak("\nKau membuka halaman pertama Grimoire...", color=Colors.MAGENTA)
                speak("Pengetahuan magis yang luar biasa masuk ke pikiranmu.", color=Colors.CYAN)
                speak("Tubuhmu memancarkan aura magis yang kuat.", color=Colors.MAGENTA)
                speak(f"\n✨ {nama}, kau telah menjadi penyihir kuat!", color=Colors.GOLD)
                speak("Profesor Elara berusaha menarik kembali buku, tapi terlambat.", color=Colors.RED)
                speak("Kini kau memiliki pilihan untuk menggunakan kekuatan ini dengan bijak atau tidak.", color=Colors.YELLOW)
                speak("Seandainya kau memilih jalan ini... siapa tahu apa yang akan terjadi.", color=Colors.MAGENTA)
                gold = tambah_gold(gold, 250, "Harta yang kau temukan")
                speak(f"\n🔮 ENDING NETRAL: Kekuatan datang dengan tanggungjawab. Semoga {nama} bijak!", color=Colors.CYAN)
            
            else:  # Pilihan D
                speak("✅ ENDING: PENJAGA PENGETAHUAN", color=Colors.CYAN)
                print_colored("="*60, Colors.BOLD)
                speak("\nKau membawa Grimoire ke perpustakaan kuno yang tersembunyi.", color=Colors.WHITE)
                speak("Tempat di mana pengetahuan dijaga dan dilindungi untuk generasi mendatang.", color=Colors.CYAN)
                speak("Peradaban berkat keputusanmu akan terus memiliki akses ke pengetahuan.", color=Colors.GREEN)
                speak(f"\n📖 {nama}, kau adalah pelindung pengetahuan!", color=Colors.GREEN)
                speak("Profesor Elara dan banyak peneliti menghormatimu.", color=Colors.CYAN)
                gold = tambah_gold(gold, 400, "Hadiah dari para akademisi")
                speak(f"\n📚 ENDING TERBAIK: Warisan {nama} akan dikenang berabad-abad!", color=Colors.GOLD)
            
            speak(CROWN)
            display_stats(nyawa, gold, kemajuan)
            
            if side_quests_done:
                speak(f"\n🎯 Side Quests yang selesaikan: {', '.join(side_quests_done)}", color=Colors.YELLOW)
        
        else:
            speak("\n❌ Saatnya untuk istirahat selamanya...", color=Colors.RED)
            speak(SKULL)
            display_stats(nyawa, gold, kemajuan)
        
        # Main lagi
        print()
        if input("🎲 Mau petualangan baru? (y/n): ").strip().lower() == 'y':
            continue
        else:
            speak(f"\n👋 Terima kasih telah bermain, {nama}!", color=Colors.CYAN)
            speak("Semoga hingga jumpa di petualangan berikutnya di dunia yang penuh misteri!", color=Colors.MAGENTA)
            break


if __name__ == "__main__":
    game_utama()
