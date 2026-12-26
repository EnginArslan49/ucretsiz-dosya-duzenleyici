import errno
import fnmatch
import os
import queue
import shutil
import sys
import threading
import webbrowser
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

SOSYAL_MEDYA = {
    "GitHub": ("https://github.com/EnginArslan49?tab=repositories", "#333333"),
    "Instagram": ("https://www.instagram.com/49engn04", "#E1306C"),
    "YouTube": ("https://www.youtube.com/@ramkafe", "#FF0000"),
    "LinkedIn": ("https://www.linkedin.com/in/engin-arslan-49e04/", "#0077B5"),
}

BG, PANEL, YAZI = "#2c3e50", "#34495e", "#ecf0f1"
SISTEM_DOSYALARI = ("desktop.ini", "thumbs.db", "*.lnk", "*.url",
                    "*.crdownload", "*.part", "*.tmp", "~$*", ".*")

# Menüde her zaman gösterilen yaygın uzantılar tanımlandı.
YAYGIN_UZANTILAR = ("doc", "docx", "xls", "xlsx", "ppt", "pptx", "pdf", "txt", "csv",
                    "jpg", "jpeg", "png", "gif", "mp3", "mp4", "avi", "mkv",
                    "zip", "rar", "7z", "exe", "msi", "iso", "py")

SORUMLULUK_METNI = (
    "Taşı seçeneğinde dosyalar kaynak klasörden alınarak hedef konuma aktarılır. "
    "Otomatik geri alma özelliği yoktur.\n\n"
    "Geliştirici Engin ARSLAN, bu işlemden doğabilecek veri kaybı, dosya bozulması "
    "veya program hatalarından sorumlu değildir. Önemli dosyalarınızı önceden "
    "yedekleyiniz.\n\n"
    "Kabul ediyorsanız Tamam, vazgeçmek için İptal butonuna basınız.")

KILAVUZ = """1. Kaynak klasörü "Gözat" ile seçin.
2. Hedef konumu seçin. Seçilmezse Masaüstü kullanılır.
3. Hariç tutulacak uzantıları açılır menüden işaretleyin (birden fazla seçilebilir).
4. İşlem türünü seçin:
   • Kopyala: Orijinal dosyalar yerinde kalır (varsayılan).
   • Taşı: Dosyalar kaynak klasörden alınıp hedefe aktarılır.
5. "Önizle" ile hangi dosyanın nereye gideceğini kontrol edin.
6. "Başlat" ile işlemi yürütün. "İptal", sıradaki dosyadan itibaren durdurur.

Notlar:
• Dosyalar Hedef/Dosya Düzenleyici - Engin ARSLAN/uzantı/ klasörlerine yerleştirilir.
• Aynı isimli dosyaların üzerine yazılmaz, numara eklenir.
• Yalnızca kaynak klasörün birinci seviyesi işlenir.
• Gizli, sistem, kısayol ve yarım indirilmiş dosyalar atlanır."""


# Çıktı klasörünün adı tanımlandı.
CIKTI_KLASORU = "Dosya Düzenleyici - Engin ARSLAN"


def anlasilir_hata(e):
    """Teknik hata, herkesin anlayacağı bir açıklamaya dönüştürüldü."""
    kod = getattr(e, "winerror", None)
    no = getattr(e, "errno", None)
    if kod in (32, 33):
        return "Dosya başka bir programda açık. Programı kapatıp tekrar deneyin."
    if kod in (39, 112) or no == errno.ENOSPC:
        return "Diskte yeterli boş alan yok. Yer açın veya başka bir konum seçin."
    if kod == 206 or no == errno.ENAMETOOLONG:
        return "Dosya adı veya klasör yolu çok uzun. Daha kısa bir konum seçin."
    if isinstance(e, PermissionError):
        return "Erişim izni yok. Dosyayı kapatın veya başka bir klasör seçin."
    if isinstance(e, FileNotFoundError):
        return "Dosya veya klasör bulunamadı. Silinmiş, taşınmış ya da yolu çok uzun olabilir."
    if isinstance(e, (FileExistsError, NotADirectoryError)):
        return "Aynı adda bir dosya olduğu için klasör oluşturulamadı."
    return "Beklenmeyen bir sorun oluştu. Uygulamayı yeniden açıp tekrar deneyin."


def masaustu_yolu():
    """Masaüstü konumu (OneDrive yönlendirmesi dahil) belirlendi."""
    if sys.platform == "win32":
        try:
            import winreg
            anahtar = r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders"
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, anahtar) as k:
                return os.path.expandvars(winreg.QueryValueEx(k, "Desktop")[0])
        except OSError:
            pass
    return os.path.join(os.path.expanduser("~"), "Desktop")


def ayni_yol(a, b):
    return os.path.normcase(os.path.abspath(a)) == os.path.normcase(os.path.abspath(b))


def haric_mi(isim, kaliplar):
    """Dosyanın hariç tutma listesinde olup olmadığı kontrol edildi."""
    ad = isim.lower()
    for k in kaliplar:
        if "*" in k or "." in k[1:]:
            if fnmatch.fnmatch(ad, k):
                return True
        elif ad.endswith("." + k.lstrip(".")):
            return True
    return False


def benzersiz_yol(yol, ayrilan=()):
    """Üzerine yazmayı önleyen benzersiz dosya adı üretildi."""
    ad, uzanti = os.path.splitext(yol)
    sayac = 1
    while os.path.exists(yol) or os.path.normcase(yol) in ayrilan:
        yol = f"{ad}_{sayac}{uzanti}"
        sayac += 1
    return yol


def plan_olustur(kaynak, hedef, haric_metni):
    """İşlenecek dosyaların listesi ve hedefleri hazırlandı."""
    kaliplar = [k.strip().lower() for k in haric_metni.split(",") if k.strip()]
    kendi = sys.executable if getattr(sys, "frozen", False) else __file__
    plan, ayrilan = [], set()
    for isim in sorted(os.listdir(kaynak), key=str.lower):
        yol = os.path.join(kaynak, isim)
        if not os.path.isfile(yol) or ayni_yol(yol, kendi):
            continue
        gizli = getattr(os.stat(yol), "st_file_attributes", 0) & 0x6  # gizli/sistem
        if gizli or haric_mi(isim, SISTEM_DOSYALARI) or haric_mi(isim, kaliplar):
            continue
        uzanti = os.path.splitext(isim)[1][1:].lower() or "uzantisiz"
        if uzanti == "uzantisiz" and "uzantisiz" in kaliplar:
            continue
        son = benzersiz_yol(os.path.join(hedef, CIKTI_KLASORU, uzanti, isim), ayrilan)
        ayrilan.add(os.path.normcase(son))
        plan.append((yol, son))
    return plan


def buton(ust, metin, komut, renk, **ek):
    return tk.Button(ust, text=metin, command=komut, bg=renk, fg="white",
                     activebackground=renk, activeforeground="white", relief="flat",
                     cursor="hand2", font=("Segoe UI", 9, "bold"), padx=10, pady=4, **ek)


class DosyaDuzenleyici:
    def __init__(self, root):
        self.root = root
        self.kuyruk = queue.Queue()
        self.iptal = threading.Event()
        self.islem_devam = False
        self.uzanti_secimi = {}
        self.tasi_onayli = False

        root.title("Dosya Düzenleyici - Engin ARSLAN")
        root.configure(bg=BG)
        # Pencere yatay olarak ekranın ortasında açıldı.
        g, y = self.ortala(root, 1040, 600)
        root.minsize(min(900, g), min(560, y))
        root.protocol("WM_DELETE_WINDOW", self.cikis)
        root.bind("<Escape>", lambda e: self.cikis())
        # Öngörülmeyen hatalar için anlaşılır bir uyarı tanımlandı.
        root.report_callback_exception = lambda tur, e, iz: messagebox.showerror(
            "Hata", anlasilir_hata(e), parent=root)

        self.arayuz_olustur()

    def ortala(self, pencere, g, y):
        """Pencere, ekranın yatay ve dikey merkezine yerleştirildi."""
        eg, ey = pencere.winfo_screenwidth(), pencere.winfo_screenheight()
        g, y = min(g, eg - 40), min(y, ey - 80)
        pencere.geometry(f"{g}x{y}+{(eg - g) // 2}+{max((ey - y) // 2, 0)}")
        return g, y

    # ---------------- ARAYÜZ ----------------
    def arayuz_olustur(self):
        ust = tk.Frame(self.root, bg=BG)
        ust.pack(fill="x", padx=15, pady=8)
        tk.Label(ust, text="📁 DOSYA DÜZENLEYİCİ", bg=BG, fg=YAZI,
                 font=("Segoe UI", 15, "bold")).pack(side="left")
        buton(ust, "❓ Nasıl Kullanılır", self.kilavuz, "#8e44ad").pack(side="right")

        alt = tk.Frame(self.root, bg=BG)
        alt.pack(side="bottom", pady=6)
        for isim, (url, renk) in SOSYAL_MEDYA.items():
            buton(alt, isim, lambda u=url: webbrowser.open(u), renk).pack(side="left", padx=3)

        self.govde = tk.Frame(self.root, bg=BG)
        self.govde.pack(fill="both", expand=True, padx=15)
        self.sol = tk.Frame(self.govde, bg=PANEL, padx=12, pady=8)
        self.sag = tk.Frame(self.govde, bg=BG)
        # Sabit yatay düzen uygulandı: solda ayarlar, sağda günlük.
        self.govde.columnconfigure(0, weight=1, uniform="yarim")
        self.govde.columnconfigure(1, weight=1, uniform="yarim")
        self.govde.rowconfigure(0, weight=1)
        self.sol.grid(row=0, column=0, sticky="new")
        self.sag.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        self.kaynak_var = tk.StringVar()
        self.hedef_var = tk.StringVar(value=masaustu_yolu())
        self.mod_var = tk.StringVar(value="kopyala")
        self.kilitlenecek = []

        self.klasor_satiri("Kaynak klasör:", self.kaynak_var)
        self.klasor_satiri("Kayıt konumu (boşsa Masaüstü):", self.hedef_var)
        # Hariç tutulacak uzantılar için açılır menü eklendi.
        self.etiket("Hariç tutulacak uzantılar:")
        self.haric_btn = tk.Menubutton(self.sol, text="Seçiniz ▾", relief="raised",
                                       anchor="w", bg="white", cursor="hand2")
        self.haric_menu = tk.Menu(self.haric_btn, tearoff=False,
                                  postcommand=self.uzantilari_doldur)
        self.haric_btn.config(menu=self.haric_menu)
        self.haric_btn.pack(fill="x")
        self.kilitlenecek.append(self.haric_btn)

        # İşlem türü seçimi eklendi.
        self.etiket("İşlem türü:")
        for metin, deger in (("Kopyala (orijinaller korunur)", "kopyala"),
                             ("Taşı (kaynaktan kaldırılır)", "tasi")):
            r = tk.Radiobutton(self.sol, text=metin, value=deger, variable=self.mod_var,
                               bg=PANEL, fg=YAZI, selectcolor=BG,
                               activebackground=PANEL, activeforeground=YAZI,
                               command=self.mod_secildi)
            r.pack(anchor="w")
            self.kilitlenecek.append(r)

        dugmeler = tk.Frame(self.sol, bg=PANEL)
        dugmeler.pack(fill="x", pady=8)
        for i in range(3):
            dugmeler.columnconfigure(i, weight=1, uniform="dugme")
        self.onizle_btn = buton(dugmeler, "🔍 Önizle", self.onizle, "#2980b9")
        self.baslat_btn = buton(dugmeler, "🗂 Başlat", self.baslat, "#27ae60")
        self.iptal_btn = buton(dugmeler, "⏹ İptal", self.iptal_et, "#d35400")
        for i, b in enumerate((self.onizle_btn, self.baslat_btn, self.iptal_btn)):
            b.grid(row=0, column=i, sticky="ew", padx=2)
        self.kilitlenecek += [self.onizle_btn, self.baslat_btn]
        # Önizle, Başlat ve İptal butonları gerekli olana kadar gizlendi.
        self.onizle_btn.grid_remove()
        self.baslat_btn.grid_remove()
        self.iptal_btn.grid_remove()
        self.kaynak_var.trace_add("write", self.kaynak_degisti)

        # İlerleme göstergesi eklendi.
        self.ilerleme = ttk.Progressbar(self.sol)
        self.ilerleme.pack(fill="x")
        self.durum = tk.Label(self.sol, text="Hazır", bg=PANEL, fg=YAZI)
        self.durum.pack(anchor="w")

        tk.Label(self.sag, text="İşlem Günlüğü:", bg=BG, fg=YAZI).pack(anchor="w")
        kaydirma = tk.Scrollbar(self.sag)
        kaydirma.pack(side="right", fill="y")
        self.log = tk.Text(self.sag, width=30, height=5, bg="#1a252f", fg=YAZI,
                           font=("Consolas", 9), state="disabled",
                           yscrollcommand=kaydirma.set)
        self.log.pack(fill="both", expand=True)
        kaydirma.config(command=self.log.yview)

    def etiket(self, metin):
        tk.Label(self.sol, text=metin, bg=PANEL, fg=YAZI,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(6, 2))

    def klasor_satiri(self, baslik, degisken):
        self.etiket(baslik)
        satir = tk.Frame(self.sol, bg=PANEL)
        satir.pack(fill="x")
        b = buton(satir, "Gözat...", lambda: self.klasor_sec(degisken), "#3498db")
        b.pack(side="right", padx=(6, 0))
        giris = tk.Entry(satir, textvariable=degisken)
        giris.pack(side="left", fill="x", expand=True, ipady=3)
        self.kilitlenecek += [giris, b]

    # ---------------- KAYNAK VE UZANTI SEÇİMİ ----------------
    def kaynak_degisti(self, *_):
        """Geçerli klasör seçildiğinde Önizle ve Başlat butonları gösterildi."""
        self.uzanti_secimi = {}
        self.secim_yazisi()
        if os.path.isdir(self.kaynak_var.get().strip()):
            self.onizle_btn.grid()
            self.baslat_btn.grid()
        else:
            self.onizle_btn.grid_remove()
            self.baslat_btn.grid_remove()

    def uzantilari_doldur(self):
        """Menü, kaynak klasördeki uzantılarla dolduruldu."""
        self.haric_menu.delete(0, "end")
        kaynak = self.kaynak_var.get().strip()
        uzantilar = set(YAYGIN_UZANTILAR)
        if os.path.isdir(kaynak):
            try:
                for isim in os.listdir(kaynak):
                    uzanti = os.path.splitext(isim)[1][1:].lower()
                    if uzanti and os.path.isfile(os.path.join(kaynak, isim)):
                        uzantilar.add(uzanti)
            except OSError:
                pass
        # Uzantısız dosyalar seçeneği listenin başına eklendi.
        for i, u in enumerate(["uzantisiz"] + sorted(uzantilar)):
            degisken = self.uzanti_secimi.setdefault(u, tk.BooleanVar())
            etiket = "Uzantısız dosyalar" if u == "uzantisiz" else "." + u
            # Uzun liste, ekrana sığması için sütunlara bölündü.
            self.haric_menu.add_checkbutton(label=etiket, variable=degisken,
                                            command=self.secim_yazisi,
                                            columnbreak=i > 0 and i % 14 == 0)
        self.haric_menu.add_separator()
        self.haric_menu.add_command(label="Seçimi temizle", command=self.secimi_temizle)

    def mod_secildi(self):
        """Taşı seçildiğinde sorumluluk reddi onayı istendi."""
        if self.mod_var.get() != "tasi":
            self.tasi_onayli = False
        elif not self.tasi_onayli:
            self.tasi_onayli = messagebox.askokcancel(
                "Sorumluluk Reddi", SORUMLULUK_METNI, icon="warning",
                default="cancel", parent=self.root)
            if not self.tasi_onayli:
                self.mod_var.set("kopyala")

    def secilen_uzantilar(self):
        return [u if u == "uzantisiz" else "." + u for u, v in sorted(self.uzanti_secimi.items()) if v.get()]

    def secim_yazisi(self):
        metin = ", ".join(self.secilen_uzantilar()) or "Seçiniz"
        if len(metin) > 45:
            metin = f"{len(self.secilen_uzantilar())} uzantı seçildi"
        self.haric_btn.config(text=metin + " ▾")

    def secimi_temizle(self):
        for degisken in self.uzanti_secimi.values():
            degisken.set(False)
        self.secim_yazisi()

    # ---------------- YARDIMCI İŞLEMLER ----------------
    def klasor_sec(self, degisken):
        secilen = filedialog.askdirectory(parent=self.root)
        if secilen:
            degisken.set(secilen)

    def log_yaz(self, mesaj):
        self.log.config(state="normal")
        self.log.insert("end", mesaj + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def plan_hazirla(self):
        """Girişler doğrulandı ve işlem planı oluşturuldu."""
        kaynak = self.kaynak_var.get().strip()
        hedef = self.hedef_var.get().strip() or masaustu_yolu()
        self.hedef_var.set(hedef)
        if not os.path.isdir(kaynak):
            messagebox.showwarning("Uyarı", "Geçerli bir kaynak klasör seçin.", parent=self.root)
            return None
        if not os.path.isdir(hedef):
            messagebox.showwarning("Uyarı", "Kayıt konumu bulunamadı.", parent=self.root)
            return None
        try:
            plan = plan_olustur(kaynak, hedef, ",".join(self.secilen_uzantilar()))
        except OSError as e:
            messagebox.showerror("Hata", f"Klasör okunamadı.\n\n{anlasilir_hata(e)}", parent=self.root)
            return None
        if not plan:
            messagebox.showinfo("Bilgi", "İşlenecek dosya bulunamadı.", parent=self.root)
        return plan

    def alt_pencere(self, baslik, g, y):
        p = tk.Toplevel(self.root)
        p.title(baslik)
        self.ortala(p, g, y)
        p.transient(self.root)
        p.grab_set()
        return p

    def onizle(self):
        plan = self.plan_hazirla()
        if not plan:
            return
        p = self.alt_pencere(f"Önizleme - {len(plan)} dosya", 780, 450)
        buton(p, "KAPAT", p.destroy, "#3498db").pack(side="bottom", pady=8)
        kaydirma = tk.Scrollbar(p)
        kaydirma.pack(side="right", fill="y")
        tablo = ttk.Treeview(p, columns=("dosya", "hedef"), show="headings",
                             yscrollcommand=kaydirma.set)
        tablo.heading("dosya", text="Dosya")
        tablo.heading("hedef", text="Gideceği Konum")
        tablo.column("dosya", width=220)
        tablo.column("hedef", width=520)
        tablo.pack(fill="both", expand=True)
        kaydirma.config(command=tablo.yview)
        for kaynak, hedef in plan:
            tablo.insert("", "end", values=(os.path.basename(kaynak), hedef))

    def kilavuz(self):
        p = self.alt_pencere("Kullanım Kılavuzu", 580, 400)
        buton(p, "TAMAM, ANLADIM", p.destroy, "#27ae60").pack(side="bottom", pady=8)
        metin = tk.Text(p, wrap="word", padx=12, pady=12, font=("Segoe UI", 10))
        metin.pack(fill="both", expand=True)
        metin.insert("1.0", KILAVUZ)
        metin.config(state="disabled")

    # ---------------- DÜZENLEME ----------------
    def baslat(self):
        if self.islem_devam:
            return
        plan = self.plan_hazirla()
        if not plan:
            return
        tasi = self.mod_var.get() == "tasi"
        # Taşıma öncesinde kullanıcı onayı alındı.
        if tasi and not messagebox.askyesno(
                "Taşıma Onayı",
                f"{len(plan)} dosya şu klasörden taşınacak:\n{self.kaynak_var.get()}\n\n"
                "Sistem veya program klasörü seçmediğinizden emin olun. Devam edilsin mi?",
                parent=self.root):
            return

        self.islem_devam = True
        self.iptal.clear()
        for w in self.kilitlenecek:
            w.config(state="disabled")
        self.iptal_btn.config(state="normal")
        self.iptal_btn.grid()  # İptal butonu görünür yapıldı.
        self.baslat_btn.grid_remove()  # Başlat butonu gizlendi.
        self.ilerleme.config(maximum=len(plan), value=0)
        threading.Thread(target=self.calistir, args=(plan, tasi), daemon=True).start()
        self.kuyrugu_izle()

    def calistir(self, plan, tasi):
        """Dosyalar arka planda işlendi; arayüze yalnızca kuyrukla bilgi aktarıldı."""
        basarili, hatalar = 0, []
        for sira, (kaynak, hedef) in enumerate(plan, 1):
            if self.iptal.is_set():
                break
            isim = os.path.basename(kaynak)
            son = None
            try:
                os.makedirs(os.path.dirname(hedef), exist_ok=True)
                son = benzersiz_yol(hedef)
                (shutil.move if tasi else shutil.copy2)(kaynak, son)
                basarili += 1
                mesaj = f"✔ {isim}"
            except Exception as e:
                # Kaynak duruyorsa yarım kalan hedef dosya temizlendi.
                if son and os.path.exists(kaynak) and os.path.isfile(son):
                    try:
                        os.remove(son)
                    except OSError:
                        pass
                aciklama = anlasilir_hata(e)
                hatalar.append(f"• {isim}: {aciklama}")
                mesaj = f"✘ {isim}: {aciklama}"
            self.kuyruk.put(("adim", sira, len(plan), mesaj))
        self.kuyruk.put(("bitti", basarili, len(plan), hatalar))

    def kuyrugu_izle(self):
        while not self.kuyruk.empty():
            tur, a, toplam, veri = self.kuyruk.get()
            if tur == "bitti":
                self.sonuc_goster(a, toplam, veri)
                return
            self.ilerleme.config(value=a)
            self.durum.config(text=f"{a}/{toplam}  (%{a * 100 // toplam})")
            self.log_yaz(veri)
        self.root.after(100, self.kuyrugu_izle)

    def iptal_et(self):
        self.iptal.set()
        self.iptal_btn.config(state="disabled")
        self.durum.config(text="İptal ediliyor...")

    # ---------------- SONUÇ VE ÇIKIŞ ----------------
    def sonuc_goster(self, basarili, toplam, hatalar):
        """Ana pencere gizlendi ve sonuç ekranı açıldı."""
        self.islem_devam = False
        if self.iptal.is_set() and basarili + len(hatalar) < toplam:
            baslik, renk = "⏹ İŞLEM İPTAL EDİLDİ", "#d35400"
        elif not hatalar:
            baslik, renk = "✅ İŞLEM TAMAMLANDI", "#27ae60"
        elif basarili:
            baslik, renk = "⚠ KISMEN TAMAMLANDI", "#d35400"
        else:
            baslik, renk = "✘ İŞLEM BAŞARISIZ OLDU", "#c0392b"

        self.root.withdraw()
        p = tk.Toplevel(self.root)
        p.title("İşlem Sonucu")
        self.ortala(p, 560, 440)
        p.protocol("WM_DELETE_WINDOW", self.root.destroy)
        tk.Label(p, text=baslik, bg=renk, fg="white", pady=14,
                 font=("Segoe UI", 14, "bold")).pack(fill="x")
        buton(p, "KAPAT", self.root.destroy, "#3498db").pack(side="bottom", pady=12)
        # Teşekkür mesajı eklendi.
        tk.Label(p, text="Dosya Düzenleyicisini kullandığınız için teşekkür ederiz.\n"
                         "Saygılarımla,\nEngin ARSLAN",
                 font=("Segoe UI", 10, "italic"), justify="center").pack(side="bottom")
        metin = tk.Text(p, wrap="word", padx=15, pady=12, font=("Segoe UI", 10))
        metin.pack(fill="both", expand=True)
        islem = "Taşınan" if self.mod_var.get() == "tasi" else "Kopyalanan"
        konum = os.path.join(self.hedef_var.get(), CIKTI_KLASORU)
        metin.insert("1.0", f"{islem} dosya: {basarili} / {toplam}\n"
                            f"Hata: {len(hatalar)}\nKonum: {konum}\n\n"
                            + "\n".join(hatalar))
        metin.config(state="disabled")
        p.lift()
        p.focus_force()

    def cikis(self):
        if self.islem_devam:
            messagebox.showwarning("İşlem Devam Ediyor",
                                   "Önce işlemi iptal edin veya bitmesini bekleyin.",
                                   parent=self.root)
        elif messagebox.askyesno("Çıkış", "Uygulamadan çıkılsın mı?", parent=self.root):
            self.root.destroy()


def main():
    root = tk.Tk()
    DosyaDuzenleyici(root)
    root.mainloop()


if __name__ == "__main__":
    main()
