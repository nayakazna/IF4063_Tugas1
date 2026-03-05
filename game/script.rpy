define r = Character("Ralof", color="#42bcf5")
define h = Character("Hadvar", color="#f54242")
define k = Character("Kapten Imperial", color="#a8a8a8")
define jb = Character("Jarl Balgruuf", color="#ffcc00")
define i = Character("Irileth", color="#8a2be2")
define g = Character("Penjaga Whiterun", color="#cccccc")
define narator = Character(None, what_italic=True)

image ralof = Transform("ralof.png", zoom=0.8)
image hadvar = Transform("hadvar.png", zoom=0.8)
image kapten = Transform("kapten.png", zoom=0.8)
image jarl = Transform("jarl.png", zoom=1.5 )
image irileth = Transform("irileth.png", zoom=0.8)
image penjaga = Transform("penjaga.png", zoom=1.5)
image kereta_kuda = Transform("kereta_kuda.png", size=(1920, 1080))
image helgen = Transform("helgen.png", size=(1920, 1080))
image naga = Transform("naga.png", size=(1920, 1080))
image riverwood = Transform("riverwood.png", size=(1920, 1080))
image whiterun = Transform("whiterun.png", size=(1920, 1080))
image watchtower = Transform("watchtower.png", size=(1920, 1080))
image dragon_soul = Transform("dragon_soul.png", size=(1920, 1080))

label start:
    play music "audio/skyrim_theme.mp3" fadein 2.0
    
    # Scene 1: Bangun di kereta kuda
    scene black
    narator "Terdengar suara derak roda kayu di atas jalanan berbatu dan bersalju yang dingin."
    narator "Kamu perlahan membuka matamu, pandanganmu masih kabur."

    scene kereta_kuda with fade
    show ralof

    r "Hey, you. You're finally awake."
    r "Kamu mencoba melintasi perbatasan itu, kan? Berjalan lurus ke dalam jebakan Imperial, sama seperti kami, dan pencuri di sana itu."
    narator "Kamu menyadari tanganmu terikat. Di depanmu duduk Ulfric Stormcloak, pemimpin pemberontakan yang memicu perang saudara di daratan Skyrim ini."
    r "Kekaisaran sudah gila. Skyrim sebelumnya baik-baik saja sampai mereka datang."

    # Scene 2: Tiba di tempat eksekusi Helgen
    hide ralof
    scene helgen with fade
    
    narator "Kereta kuda berhenti di sebuah benteng bernama Helgen. Para tahanan digiring keluar menuju balok eksekusi."
    
    show kapten at right
    k "Selanjutnya, tahanan berbaju compang-camping itu! Maju ke balok eksekusi!"
    
    show hadvar at left
    h "Tunggu, dia tidak ada di daftar. Siapa kamu?"
    
    menu:
        "Siapa namamu?"
        
        "Saya adalah seorang petualang yang tersesat.":
            h "Sayang sekali kamu berada di tempat yang salah pada waktu yang salah. Kapten, apa yang harus kita lakukan?"
            k "Persetan dengan daftar itu. Eksekusi dia!"
            
        "Diam dan menatap dengan tajam.":
            h "Tidak mau bicara? Terserah. Kapten, dia tidak ada di daftar."
            k "Persetan dengan daftar itu. Eksekusi dia!"

    # Scene 3: Klimaks / Serangan Naga
    hide kapten
    hide hadvar
    
    narator "Kamu dipaksa berlutut. Algojo mengangkat kapaknya tinggi-tinggi. Saat kamu mengira hidupmu akan berakhir..."
    
    with vpunch
    narator "GRAAAAAWRRRR!!!"
    
    scene naga with hpunch
    show ralof
    
    r "Naga! Bagaimana mungkin makhluk itu kembali ke dunia ini?!"
    k "Pemanah, tembak makhluk itu!"
    r "Hei! Jangan hanya diam di sana! Ayo, lari ke menara, sekarang!"
    
    hide ralof
    scene black with fade
    
    narator "Serangan naga bernama Alduin itu menghancurkan Helgen hingga rata dengan tanah, namun secara ironis, ia menyelamatkan nyawamu."
    narator "Dari titik inilah, takdirmu sebagai Dovahkiin—sang Dragonborn—dimulai. Sebuah perjalanan epik untuk menghentikan kehancuran dunia."

    # Scene 4: Perjalanan ke Whiterun
    scene riverwood with fade
    narator "Setelah berhasil lolos dari reruntuhan Helgen melalui gua bawah tanah, kamu menuju desa Riverwood."
    narator "Penduduk desa yang panik memintamu untuk segera memperingatkan Jarl (penguasa) di kota Whiterun tentang ancaman naga."

    scene whiterun with fade
    show jarl
    
    jb "Jadi, naga itu benar-benar ada? Dan ia menghancurkan Helgen?"
    jb "Terima kasih telah membawa kabar ini. Tapi ancaman belum berakhir. Pengintaiku melaporkan ada naga lain yang menyerang Menara Pengawas Barat!"
    jb "Irileth, pimpin pasukan penjaga. Dan kau, pengembara, kau punya pengalaman menghadapi makhluk itu. Ikutlah dengan mereka!"

    # Scene 5: Pertarungan di Menara Pengawas Barat
    hide jarl
    scene watchtower with fade
    narator "Kamu tiba di Menara Pengawas Barat yang separuhnya telah hancur dan terbakar. Tiba-tiba, bayangan bersayap raksasa menutupi langit."

    with vpunch
    show irileth
    
    i "Bersiaplah! Naga itu kembali! Gunakan panah dan sihir kalian!"
    narator "Pertarungan sengit terjadi. Api menyembur dari rahang sang naga, Mirmulnir. Namun, dengan keberanian dan sisa-sisa tenaga, kamu berhasil mendaratkan serangan mematikan."

    # Scene 6: Menyerap Jiwa Naga
    hide irileth
    scene dragon_soul with Fade(0.5, 1.0, 0.5, color="#fff")
    
    narator "Saat naga itu mati, sesuatu yang luar biasa terjadi. Tubuh naga itu terbakar menjadi abu, dan energi bercahaya mengalir deras, merasuk ke dalam tubuhmu."
    
    show penjaga
    g "Demi para Dewa... Kau menyerap jiwanya!"
    g "Itu hanya bisa berarti satu hal... Mitos itu benar. Kau adalah seorang Dragonborn!"

    menu:
        "Apa itu Dragonborn?":
            g "Dalam legenda kuno, Dragonborn atau 'Dovahkiin' adalah manusia yang terlahir dengan darah dan jiwa seekor naga."
        "Aku tidak tahu apa yang baru saja terjadi.":
            g "Kau menyerap kekuatan naga itu! Kau adalah Dovahkiin! Dragonborn!"
            
    g "Hanya seorang Dragonborn yang bisa membunuh naga secara permanen dengan menyerap jiwanya, dan menggunakan kekuatan suara mereka... Thu'um!"

    hide penjaga
    with hpunch
    narator "Tiba-tiba, suara gemuruh bergema dari puncak Gunung High Hrothgar, mengguncang seluruh daratan Skyrim."
    narator "Suara para tetua memanggil sebuah nama dalam bahasa naga: 'DO-VAH-KIIN!'"
    
    scene black with fade
    narator "Kini jelas sudah. Takdirmu bukan sekadar bertahan hidup dari eksekusi. Kamu adalah sang Dragonborn, pahlawan yang ditakdirkan untuk menyelamatkan dunia."
    
    return