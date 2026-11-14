import os
import shutil
import sys
import webbrowser
import tkinter as tk
from tkinter import filedialog, messagebox
import threading


# ======================================================================
# SOSYAL MEDYA BAĞLANTILARI
# ======================================================================
SOSYAL_MEDYA = {
    "GitHub":    {"url": "https://github.com/EnginArslan49?tab=repositories", "ikon": "🐙", "renk": "#333333"},
    "LinkedIn":  {"url": "https://www.linkedin.com/in/engin-arslan-49e04/",   "ikon": "💼", "renk": "#0077B5"},
    "Instagram": {"url": "https://www.instagram.com/49engn04",                "ikon": "📸", "renk": "#E1306C"},
    "YouTube":   {"url": "https://www.youtube.com/@ramkafe",                  "ikon": "▶",  "renk": "#FF0000"},
}


class DosyaDuzenleyici:
    def __init__(self, root):
        self.root = root
        self.root.title("Dosya Düzenleyici - Engin ARSLAN")
        self.root.configure(bg="#2c3e50")
        self.root.resizable(False, False)

        # Pencere boyutu
        genislik = 680
        yukseklik = 720

        # Ekranın ortasına yerleştir
        ekran_genislik = self.root.winfo_screenwidth()
        ekran_yukseklik = self.root.winfo_screenheight()
        x = (ekran_genislik - genislik) // 2
        y = (ekran_yukseklik - yukseklik) // 2
        self.root.geometry(f"{genislik}x{yukseklik}+{x}+{y}")

        self.islem_devam = False

        # Pencere kapatma (X) butonunu yakala
        self.root.protocol("WM_DELETE_WINDOW", self.carpıya_basildi)
        self.root.bind("<Escape>", lambda e: self.carpıya_basildi())

        self.arayuz_olustur()

    # ==================================================================
    # ÇIKIŞ İŞLEMLERİ
    # ==================================================================
    def carpıya_basildi(self):
        if self.islem_devam:
            messagebox.showwarning(
                "İşlem Devam Ediyor",
                "Lütfen mevcut işlemin bitmesini bekleyin.\n\n"
                "İşlem tamamlandıktan sonra çıkış yapabilirsiniz.",
                parent=self.root
            )
            return

        cevap = messagebox.askyesno(
            "Çıkış Onayı",
            "Uygulamadan çıkmak istediğinize emin misiniz?\n\n"
            "Engin ARSLAN tarafından geliştirilmiştir.",
            parent=self.root
        )
        if cevap:
            self.guvenli_cikis()

    def cikis_butonuna_basildi(self):
        if self.islem_devam:
            messagebox.showwarning(
                "İşlem Devam Ediyor",
                "Lütfen mevcut işlemin bitmesini bekleyin.\n\n"
                "İşlem tamamlandıktan sonra çıkış yapabilirsiniz.",
                parent=self.root
            )
            return

        cevap = messagebox.askyesno(
            "Çıkış Onayı",
            "Uygulamadan çıkmak istediğinize emin misiniz?\n\n"
            "Engin ARSLAN tarafından geliştirilmiştir.",
            parent=self.root
        )
        if cevap:
            self.guvenli_cikis()

    def guvenli_cikis(self):
        try:
            self.root.quit()
            self.root.destroy()
        except Exception:
            pass
        finally:
            sys.exit(0)

    # ==================================================================
    # SOSYAL MEDYA
    # ==================================================================
    def sosyal_medya_ac(self, url):
        try:
            webbrowser.open(url)
        except Exception as e:
            messagebox.showerror(
                "Hata",
                f"Bağlantı açılamadı:\n{e}\n\nURL: {url}",
                parent=self.root
            )

    # ==================================================================
    # ARAYÜZ
    # ==================================================================
    def arayuz_olustur(self):
        # --- BAŞLIK ---
        tk.Label(
            self.root,
            text="📁 DOSYA DÜZENLEYİCİ",
            font=("Segoe UI", 18, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        ).pack(pady=(12, 2))

        tk.Label(
            self.root,
            text="Dosyalarınızı uzantılarına göre otomatik düzenleyin",
            font=("Segoe UI", 10),
            bg="#2c3e50",
            fg="#bdc3c7"
        ).pack(pady=(0, 10))

        # --- ÜST BUTON ÇUBUĞU ---
        ust_cerceve = tk.Frame(self.root, bg="#2c3e50")
        ust_cerceve.pack(fill="x", padx=20, pady=(0, 8))

        tk.Button(
            ust_cerceve,
            text="❓ NASIL KULLANILIR?",
            command=self.kullanim_kilavuzu_goster,
            font=("Segoe UI", 9, "bold"),
            bg="#8e44ad",
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=5
        ).pack(side="left")

        self.cikis_btn = tk.Button(
            ust_cerceve,
            text="❌  ÇIKIŞ",
            command=self.cikis_butonuna_basildi,
            font=("Segoe UI", 9, "bold"),
            bg="#c0392b",
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=5
        )
        self.cikis_btn.pack(side="right")

        # --- KLAÖR SEÇME ---
        cerceve = tk.Frame(self.root, bg="#34495e", padx=15, pady=12)
        cerceve.pack(padx=20, pady=5, fill="x")

        tk.Label(
            cerceve,
            text="Düzenlenecek Klasör:",
            font=("Segoe UI", 10, "bold"),
            bg="#34495e",
            fg="#ecf0f1"
        ).pack(anchor="w")

        yol_cerceve = tk.Frame(cerceve, bg="#34495e")
        yol_cerceve.pack(fill="x", pady=(5, 0))

        self.yol_var = tk.StringVar()
        self.yol_entry = tk.Entry(
            yol_cerceve,
            textvariable=self.yol_var,
            font=("Segoe UI", 10),
            state="readonly"
        )
        self.yol_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

        tk.Button(
            yol_cerceve,
            text="Gözat...",
            command=self.klasor_sec,
            font=("Segoe UI", 10, "bold"),
            bg="#3498db",
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=15
        ).pack(side="right")

        # --- DÜZENLE BUTONU ---
        self.duzenle_btn = tk.Button(
            self.root,
            text="🗂️  DÜZENLEMEYİ BAŞLAT",
            command=self.duzenlemeyi_baslat,
            font=("Segoe UI", 12, "bold"),
            bg="#27ae60",
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=20,
            pady=10
        )
        self.duzenle_btn.pack(pady=12)

        # --- LOG ALANI ---
        tk.Label(
            self.root,
            text="İşlem Günlüğü:",
            font=("Segoe UI", 10, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        ).pack(anchor="w", padx=20)

        log_cerceve = tk.Frame(self.root, bg="#2c3e50")
        log_cerceve.pack(padx=20, pady=(5, 8), fill="both", expand=True)

        self.log_text = tk.Text(
            log_cerceve,
            height=8,
            font=("Consolas", 9),
            bg="#1a252f",
            fg="#ecf0f1",
            relief="flat",
            state="disabled"
        )
        self.log_text.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(log_cerceve, command=self.log_text.yview)
        scrollbar.pack(side="right", fill="y")
        self.log_text.config(yscrollcommand=scrollbar.set)

        # --- SOSYAL MEDYA BÖLÜMÜ ---
        self.sosyal_medya_olustur()

        # --- ALT BİLGİ ---
        tk.Label(
            self.root,
            text="© Engin ARSLAN  •  Tüm hakları saklıdır.",
            font=("Segoe UI", 8, "italic"),
            bg="#2c3e50",
            fg="#7f8c8d"
        ).pack(pady=(0, 8))

    def sosyal_medya_olustur(self):
        """Sosyal medya butonlarını oluşturur."""
        ayirici = tk.Frame(self.root, height=1, bg="#34495e")
        ayirici.pack(fill="x", padx=20, pady=(0, 8))

        tk.Label(
            self.root,
            text="🌐  Beni Sosyal Medyada Takip Edin",
            font=("Segoe UI", 10, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1"
        ).pack(pady=(0, 6))

        sosyal_cerceve = tk.Frame(self.root, bg="#2c3e50")
        sosyal_cerceve.pack(pady=(0, 10))

        for isim, bilgi in SOSYAL_MEDYA.items():
            btn = tk.Button(
                sosyal_cerceve,
                text=f"{bilgi['ikon']}  {isim}",
                command=lambda u=bilgi["url"]: self.sosyal_medya_ac(u),
                font=("Segoe UI", 9, "bold"),
                bg=bilgi["renk"],
                fg="white",
                activebackground=bilgi["renk"],
                activeforeground="white",
                relief="flat",
                cursor="hand2",
                padx=10,
                pady=6,
                bd=0
            )
            btn.pack(side="left", padx=4)

            # Hover efekti
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg="#555555"))
            btn.bind("<Leave>", lambda e, b=btn, r=bilgi["renk"]: b.configure(bg=r))

    # ==================================================================
    # KULLANIM KILAVUZU
    # ==================================================================
    def kullanim_kilavuzu_goster(self):
        pencere = tk.Toplevel(self.root)
        pencere.title("Kullanım Kılavuzu - Dosya Düzenleyici")
        pencere.configure(bg="#ecf0f1")
        pencere.resizable(False, False)
        pencere.transient(self.root)
        pencere.protocol("WM_DELETE_WINDOW", lambda: None)

        # Ekranın ortasına yerleştir
        genislik = 720
        yukseklik = 680
        ekran_genislik = pencere.winfo_screenwidth()
        ekran_yukseklik = pencere.winfo_screenheight()
        x = (ekran_genislik - genislik) // 2
        y = (ekran_yukseklik - yukseklik) // 2
        pencere.geometry(f"{genislik}x{yukseklik}+{x}+{y}")

        # Başlık
        tk.Label(
            pencere,
            text="📖  KULLANIM KILAVUZU",
            font=("Segoe UI", 15, "bold"),
            bg="#8e44ad",
            fg="white",
            pady=12
        ).pack(fill="x")

        tk.Label(
            pencere,
            text="Dosya Düzenleyici - Engin ARSLAN",
            font=("Segoe UI", 9, "italic"),
            bg="#8e44ad",
            fg="#ecf0f1"
        ).pack(fill="x", pady=(0, 10))

        # İçerik
        ana_cerceve = tk.Frame(pencere, bg="#ecf0f1")
        ana_cerceve.pack(fill="both", expand=True, padx=15, pady=10)

        metin = tk.Text(
            ana_cerceve,
            font=("Segoe UI", 10),
            bg="#ffffff",
            fg="#2c3e50",
            relief="flat",
            wrap="word",
            padx=15,
            pady=15
        )
        metin.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(ana_cerceve, command=metin.yview)
        scrollbar.pack(side="right", fill="y")
        metin.config(yscrollcommand=scrollbar.set)

        icerik = """
1. UYGULAMANIN AMACI
═══════════════════════════════════════════════════

Bu uygulama, seçtiğiniz bir klasördeki karışık dosyaları
uzantılarına göre otomatik olarak düzenler. Örneğin:

  • Tüm .jpg dosyaları  →  Düzenleme/jpg/  klasörüne
  • Tüm .pdf dosyaları  →  Düzenleme/pdf/  klasörüne
  • Tüm .mp4 dosyaları  →  Düzenleme/mp4/  klasörüne
  • Uzantısız dosyalar  →  Düzenleme/uzantisiz/ klasörüne

taşınır. Böylece dağınık bir klasör, saniyeler içinde
düzenli bir arşive dönüşür.


2. ADIM ADIM KULLANIM
═══════════════════════════════════════════════════

ADIM 1 — Klasör Seçin
  ▸ "Gözat..." butonuna tıklayın.
  ▸ Düzenlemek istediğiniz klasörü seçin.
  ▸ Seçilen yol ekranda görünecektir.

ADIM 2 — İşlemi Başlatın
  ▸ "DÜZENLEMEYİ BAŞLAT" butonuna tıklayın.
  ▸ İşlem arka planda çalışır; arayüz donmaz.
  ▸ İlerlemeyi "İşlem Günlüğü" alanından canlı izleyin.

ADIM 3 — Sonucu Kontrol Edin
  ▸ İşlem bittiğinde başarı penceresi açılır.
  ▸ "TAMAM" butonuna basarak pencereyi kapatın.
  ▸ Seçtiğiniz klasörde "Düzenleme" adında yeni bir
    klasör oluşmuş olacaktır.


3. KLASÖR YAPISI (ÖRNEK)
═══════════════════════════════════════════════════

İŞLEM ÖNCESİ (karışık):
   Belgelerim/
   ├── foto1.jpg
   ├── foto2.JPG
   ├── belge.pdf
   ├── video.mp4
   └── README

İŞLEM SONRASI (düzenli):
   Belgelerim/
   └── Düzenleme/
       ├── jpg/
       │   ├── foto1.jpg
       │   └── foto2.JPG
       ├── pdf/
       │   └── belge.pdf
       ├── mp4/
       │   └── video.mp4
       └── uzantisiz/
           └── README


4. ÖNEMLİ NOTLAR ve İPUÇLARI
═══════════════════════════════════════════════════

⚠  Uygulamanın kendi EXE dosyası düzenleme sırasında
   atlanır; yanlışlıkla taşınmaz.

⚠  Aynı isimde dosya varsa otomatik olarak numaralandırılır:
   ornek.jpg → ornek_1.jpg → ornek_2.jpg ...

⚠  Dosyalar SİLİNMEZ, sadece "Düzenleme" klasörüne taşınır.

⚠  .JPG, .jpg, .Jpg gibi büyük/küçük harf farkları aynı
   klasöre (jpg) toplanır.

⚠  İşlem sırasında uygulamayı kapatmayın. Kapatmaya
   çalışırsanız uyarı alırsınız.

💡 İPUCU: EXE dosyasını düzenlenecek klasörün içine
   koymanız gerekmez. Masaüstünde tutup "Gözat" ile
   istediğiniz klasörü seçebilirsiniz.


5. ÇIKIŞ HAKKINDA
═══════════════════════════════════════════════════

▸ Uygulamadan çıkmak için sağ üstteki "❌ ÇIKIŞ"
  butonunu kullanın.
▸ Pencereyi X (çarpı) ile kapatmak isterseniz onay
  sorulacaktır.
▸ İşlem devam ederken çıkış yapılamaz.


6. SOSYAL MEDYA
═══════════════════════════════════════════════════

Uygulamanın alt kısmındaki renkli butonlara tıklayarak
Engin ARSLAN'ın sosyal medya hesaplarına ulaşabilirsiniz:

  🐙 GitHub    →  github.com/EnginArslan49
  💼 LinkedIn  →  linkedin.com/in/engin-arslan-49e04
  📸 Instagram →  instagram.com/49engn04
  ▶  YouTube   →  youtube.com/@ramkafe


7. SSS (SIKÇA SORULAN SORULAR)
═══════════════════════════════════════════════════

S: Dosyalarım silinir mi?
C: Hayır. Sadece "Düzenleme" klasörüne taşınır.

S: Alt klasörlerdeki dosyalar da düzenlenir mi?
C: Hayır. Yalnızca seçtiğiniz klasörün birinci
   seviyesindeki dosyalar işlenir.

S: İşlem geri alınabilir mi?
C: Otomatik geri alma yoktur. Taşınan dosyaları
   isterseniz elle eski yerlerine taşıyabilirsiniz.

S: EXE'yi nereye koymalıyım?
C: İstediğiniz yere (Masaüstü önerilir).


═══════════════════════════════════════════════════
Bu yazılım, dosya yönetimini kolaylaştırmak amacıyla
Engin ARSLAN tarafından geliştirilmiştir.

© Engin ARSLAN — Tüm hakları saklıdır.
═══════════════════════════════════════════════════
"""

        metin.insert("1.0", icerik)
        metin.config(state="disabled")

        tk.Button(
            pencere,
            text="TAMAM, ANLADIM",
            command=pencere.destroy,
            font=("Segoe UI", 11, "bold"),
            bg="#27ae60",
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=40,
            pady=8
        ).pack(pady=12)

    # ==================================================================
    # YARDIMCI FONKSİYONLAR
    # ==================================================================
    def log_yaz(self, mesaj):
        self.log_text.config(state="normal")
        self.log_text.insert("end", mesaj + "\n")
        self.log_text.see("end")
        self.log_text.config(state="disabled")

    def klasor_sec(self):
        secilen = filedialog.askdirectory(
            title="Düzenlenecek Klasörü Seçin",
            parent=self.root
        )
        if secilen:
            self.yol_var.set(secilen)
            self.log_yaz(f"✔ Klasör seçildi: {secilen}")

    # ==================================================================
    # DÜZENLEME İŞLEMİ
    # ==================================================================
    def duzenlemeyi_baslat(self):
        kaynak = self.yol_var.get().strip()
        if not kaynak or not os.path.isdir(kaynak):
            messagebox.showwarning(
                "Uyarı",
                "Lütfen önce geçerli bir klasör seçin.",
                parent=self.root
            )
            return

        if self.islem_devam:
            messagebox.showinfo(
                "Bilgi",
                "Zaten devam eden bir işlem var.",
                parent=self.root
            )
            return

        self.log_text.config(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.config(state="disabled")

        self.duzenle_btn.config(state="disabled", bg="#7f8c8d")
        self.cikis_btn.config(state="disabled", bg="#7f8c8d")
        self.islem_devam = True

        thread = threading.Thread(target=self.duzenle, args=(kaynak,), daemon=True)
        thread.start()

    def duzenle(self, kaynak):
        try:
            self.log_yaz("⏳ İşlem başlatılıyor...")

            duzenleme_klasoru = os.path.join(kaynak, "Düzenleme")
            os.makedirs(duzenleme_klasoru, exist_ok=True)
            self.log_yaz(f"📁 Oluşturuldu: {duzenleme_klasoru}")

            tasinan = 0
            hatalar = 0
            kendi_exe_adi = os.path.basename(sys.executable).lower()

            for isim in os.listdir(kaynak):
                tam_yol = os.path.join(kaynak, isim)

                if not os.path.isfile(tam_yol):
                    continue

                if isim.lower() == kendi_exe_adi:
                    self.log_yaz(f"  ⏭ Atlandı (uygulama): {isim}")
                    continue

                _, uzanti = os.path.splitext(isim)
                alt_klasor_adi = uzanti[1:].lower() if uzanti else "uzantisiz"

                alt_klasor = os.path.join(duzenleme_klasoru, alt_klasor_adi)
                os.makedirs(alt_klasor, exist_ok=True)

                hedef_yol = os.path.join(alt_klasor, isim)
                sayac = 1
                ad, uz = os.path.splitext(isim)
                while os.path.exists(hedef_yol):
                    hedef_yol = os.path.join(alt_klasor, f"{ad}_{sayac}{uz}")
                    sayac += 1

                try:
                    shutil.move(tam_yol, hedef_yol)
                    self.log_yaz(f"  ✔ {isim} → Düzenleme/{alt_klasor_adi}/")
                    tasinan += 1
                except Exception as e:
                    self.log_yaz(f"  ✘ HATA: {isim} - {e}")
                    hatalar += 1

            self.log_yaz("")
            self.log_yaz("=" * 55)
            self.log_yaz("📊 ÖZET")
            self.log_yaz(f"   Taşınan dosya : {tasinan}")
            self.log_yaz(f"   Hata          : {hatalar}")
            self.log_yaz("=" * 55)

            self.root.after(0, lambda: self.islemi_bitir(tasinan, duzenleme_klasoru))

        except Exception as e:
            self.log_yaz(f"✘ Genel hata: {e}")
            self.root.after(0, lambda: self.hata_goster(str(e)))

    def islemi_bitir(self, tasinan, klasor):
        self.islem_devam = False
        self.duzenle_btn.config(state="normal", bg="#27ae60")
        self.cikis_btn.config(state="normal", bg="#c0392b")

        if tasinan > 0:
            self.basari_mesaji_goster(tasinan, klasor)
        else:
            messagebox.showinfo(
                "Bilgi",
                "Taşınacak dosya bulunamadı.\n\n"
                "Klasör boş olabilir veya tüm dosyalar zaten düzenlenmiş olabilir.",
                parent=self.root
            )

    def hata_goster(self, mesaj):
        self.islem_devam = False
        self.duzenle_btn.config(state="normal", bg="#27ae60")
        self.cikis_btn.config(state="normal", bg="#c0392b")
        messagebox.showerror(
            "Hata",
            f"İşlem sırasında hata oluştu:\n\n{mesaj}",
            parent=self.root
        )

    # ==================================================================
    # BAŞARI PENCERESİ
    # ==================================================================
    def basari_mesaji_goster(self, tasinan, klasor):
        pencere = tk.Toplevel(self.root)
        pencere.title("İşlem Başarılı")
        pencere.resizable(False, False)
        pencere.configure(bg="#ffffff")
        pencere.transient(self.root)
        pencere.protocol("WM_DELETE_WINDOW", lambda: None)

        # Ekranın ortasına yerleştir
        genislik = 560
        yukseklik = 520
        ekran_genislik = pencere.winfo_screenwidth()
        ekran_yukseklik = pencere.winfo_screenheight()
        x = (ekran_genislik - genislik) // 2
        y = (ekran_yukseklik - yukseklik) // 2
        pencere.geometry(f"{genislik}x{yukseklik}+{x}+{y}")

        tk.Label(
            pencere,
            text="✅  İŞLEM BAŞARIYLA TAMAMLANDI",
            font=("Segoe UI", 14, "bold"),
            bg="#27ae60",
            fg="white",
            pady=15
        ).pack(fill="x")

        mesaj_cerceve = tk.Frame(pencere, bg="#ffffff", padx=25, pady=20)
        mesaj_cerceve.pack(fill="both", expand=True)

        mesaj_metni = (
            f"Sayın Kullanıcı,\n\n"
            f"Seçmiş olduğunuz klasördeki dosyalar, uzantılarına göre "
            f"başarılı bir şekilde düzenlenmiştir.\n\n"
            f"📊  Taşınan Dosya Sayısı : {tasinan}\n"
            f"📁  Hedef Klasör         : Düzenleme/\n\n"
            f"Tüm dosyalarınız 'Düzenleme' klasörü altında, uzantılarına "
            f"uygun alt klasörlerde güvenli bir şekilde depolanmıştır. "
            f"Hiçbir veri kaybı yaşanmamıştır.\n\n"
            f"Bu yazılım, dosya yönetimini kolaylaştırmak amacıyla "
            f"Engin ARSLAN tarafından geliştirilmiştir.\n\n"
            f"İyi çalışmalar dileriz."
        )

        tk.Label(
            mesaj_cerceve,
            text=mesaj_metni,
            font=("Segoe UI", 10),
            bg="#ffffff",
            fg="#2c3e50",
            justify="left",
            wraplength=500
        ).pack(anchor="w")

        tk.Label(
            mesaj_cerceve,
            text="— Engin ARSLAN",
            font=("Segoe UI", 10, "italic"),
            bg="#ffffff",
            fg="#7f8c8d"
        ).pack(anchor="e", pady=(10, 0))

        # Sosyal medya butonları
        sosyal_cerceve = tk.Frame(pencere, bg="#ffffff")
        sosyal_cerceve.pack(pady=(0, 8))

        tk.Label(
            sosyal_cerceve,
            text="🌐  Takip edin:",
            font=("Segoe UI", 9, "bold"),
            bg="#ffffff",
            fg="#2c3e50"
        ).pack(side="left", padx=(0, 8))

        for isim, bilgi in SOSYAL_MEDYA.items():
            tk.Button(
                sosyal_cerceve,
                text=bilgi["ikon"],
                command=lambda u=bilgi["url"]: self.sosyal_medya_ac(u),
                font=("Segoe UI", 11, "bold"),
                bg=bilgi["renk"],
                fg="white",
                relief="flat",
                cursor="hand2",
                padx=8,
                pady=2,
                bd=0
            ).pack(side="left", padx=2)

        tk.Button(
            pencere,
            text="TAMAM",
            command=pencere.destroy,
            font=("Segoe UI", 11, "bold"),
            bg="#3498db",
            fg="white",
            relief="flat",
            cursor="hand2",
            padx=40,
            pady=8
        ).pack(pady=12)


# ======================================================================
def main():
    root = tk.Tk()
    app = DosyaDuzenleyici(root)
    root.mainloop()


if __name__ == "__main__":
    main()