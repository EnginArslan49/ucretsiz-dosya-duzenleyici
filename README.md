<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=220&section=header&text=Dosya%20D%C3%BCzenleyici&fontSize=55&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=%C3%9Ccretsiz%20Masa%C3%BCst%C3%BC%20Uygulamas%C4%B1&descAlignY=58" width="100%" alt="Dosya Düzenleyici"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&duration=3000&pause=800&color=2F81F7&center=true&vCenter=true&width=650&lines=%F0%9F%93%81+Da%C4%9F%C4%B1n%C4%B1k+klas%C3%B6rleri+saniyeler+i%C3%A7inde+d%C3%BCzenleyin;%F0%9F%97%82%EF%B8%8F+Uzant%C4%B1ya+g%C3%B6re+otomatik+klas%C3%B6rleme;%F0%9F%9B%A1%EF%B8%8F+Dosyalar+silinmez%2C+kopyalan%C4%B1r;%F0%9F%93%A6+S%C4%B1f%C4%B1r+harici+ba%C4%9F%C4%B1ml%C4%B1l%C4%B1k" alt="Özellik tanıtımı"/>

<br/>

![Python](https://img.shields.io/badge/Python-3.7%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-2EA44F?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-F1C40F?style=for-the-badge)
![Version](https://img.shields.io/badge/S%C3%BCr%C3%BCm-1.1.0-orange?style=for-the-badge)

[![v1.1.0 İndir](https://img.shields.io/badge/%E2%AC%87%EF%B8%8F_%C4%B0ndir-v1.1.0-2EA44F?style=for-the-badge)](https://github.com/EnginArslan49/ucretsiz-dosya-duzenleyici/releases/tag/v1.1.0)

**[Özellikler](#-özellikler)** •
**[Arayüz](#-arayüz)** •
**[Kurulum](#-kurulum)** •
**[Kullanım](#-kullanım)** •
**[Derleme](#-exe-olarak-derleme)** •
**[SSS](#-sık-sorulan-sorular)** •
**[İletişim](#-iletişim)**

</div>

---

## 🎯 Uygulama Hakkında

**Dosya Düzenleyici**, karışık bir klasörü düzenli bir arşive dönüştürür. Seçtiğiniz klasördeki dosyaları **uzantılarına göre** gruplandırır ve `Düzenleme` adlı bir alt klasörde toplar.

> 💡 İndirilenler klasörünüz dağınıksa veya fotoğraf, video ve belgeleriniz birbirine karıştıysa tek tıkla düzenleyin.

---

## ✨ Özellikler

| 🗂️ Düzenleme | 🎨 Kullanım Deneyimi | 🔒 Güvenlik |
|---|---|---|
| Uzantıya göre otomatik klasörleme | Sade ve modern Tkinter arayüzü | Dosyalar silinmez, kopyalanır |
| Uzantısız dosyalar için `uzantisiz/` | Canlı işlem günlüğü | Aynı isimli dosyalar numaralandırılır |
| `.JPG` ve `.jpg` aynı klasöre gider | Entegre kullanım kılavuzu | Uygulama kendi EXE'sini kopyalamaz |
| Tüm çıktı `Düzenleme/` altında | Ekran ortasında açılır | Onaylı çıkış mekanizması |
| Yalnızca birinci seviye dosyalar işlenir | Arka planda çalışır, arayüz donmaz | İşlem sırasında çıkış engellenir |

---

## 🖼 Arayüz

<div align="center">

<img src="https://github.com/EnginArslan49/ucretsiz-dosya-duzenleyici/blob/master/v1.1.0/arayuzler/001-Aray%C3%BCz.png?raw=true" alt="Dosya Düzenleyici arayüzü" width="700"/>

</div>

---

## 🚀 Kurulum

### Gereksinimler

| Gereksinim | Minimum | Önerilen |
|---|---|---|
| Python | 3.7 | 3.10+ |
| İşletim sistemi | Windows 7 (Python 3.8'e kadar) | Windows 10/11 |
| RAM | 64 MB | 128 MB+ |
| Disk alanı | 5 MB (kaynak) / 15 MB (EXE) | — |

### Yöntem 1: Python ile çalıştırma

```bash
git clone https://github.com/EnginArslan49/ucretsiz-dosya-duzenleyici.git
cd ucretsiz-dosya-duzenleyici
python dosya_duzenleyici.py
```

### Yöntem 2: Hazır EXE

En güncel sürüm olan [**v1.1.0** sayfasından](https://github.com/EnginArslan49/ucretsiz-dosya-duzenleyici/releases/tag/v1.1.0) `DosyaDuzenleyici_EnginARSLAN.exe` dosyasını indirip çift tıklayın. **Python kurulumu gerekmez.**

> [!WARNING]
> İmzasız EXE dosyaları ilk çalıştırmada Windows SmartScreen uyarısı verebilir. Dosyayı bu depodan indirdiğinizden eminseniz **Daha fazla bilgi → Yine de çalıştır** seçeneğini kullanın.

---

## 📖 Kullanım

```mermaid
flowchart LR
    A([📂 Gözat]) --> B([🗂️ Düzenlemeyi Başlat]) --> C([📊 Günlüğü İzle]) --> D([🎉 Tamam])
```

1. **Gözat...** ile düzenlenecek klasörü seçin.
2. **DÜZENLEMEYİ BAŞLAT** butonuna tıklayın.
3. **İşlem Günlüğü**'nden dosyaların durumunu canlı izleyin.
4. Başarı penceresindeki özeti inceleyip **TAMAM**'a basın.

Ayrıntılı rehber için uygulama içindeki **❓ NASIL KULLANILIR?** butonunu kullanabilirsiniz.

### Öncesi ve sonrası

<table>
<tr><th>Öncesi</th><th>Sonrası</th></tr>
<tr>
<td valign="top">

```
Belgelerim/
├── foto1.jpg
├── foto2.JPG
├── belge.pdf
├── video.mp4
└── README
```

</td>
<td valign="top">

```
Belgelerim/
├── (orijinal dosyalar yerinde kalır)
└── Düzenleme/
    ├── jpg/
    │   ├── foto1.jpg
    │   └── foto2.JPG
    ├── pdf/belge.pdf
    ├── mp4/video.mp4
    └── uzantisiz/README
```

</td>
</tr>
</table>

Hedefte aynı isimde dosya varsa üzerine yazılmaz: `foto1.jpg` → `foto1_1.jpg`

---

## 🛠 EXE Olarak Derleme

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --clean --name "DosyaDuzenleyici_EnginARSLAN" dosya_duzenleyici.py
```

Çıktı `dist/` klasöründe oluşur. Özel simge için `--icon=ikon.ico` ekleyin.

<details>
<summary><b>Derleme parametreleri</b></summary>

| Parametre | Açıklama |
|---|---|
| `--onefile` | Tek `.exe` dosyası üretir |
| `--windowed` | Konsol penceresi açmaz |
| `--clean` | Önceki derleme kalıntılarını temizler |
| `--name` | Çıktı dosyasının adı |
| `--icon` | Özel simge ekler |

</details>

---

## 🔧 Teknik Detaylar

| Teknoloji | Amaç |
|---|---|
| Tkinter | Grafik arayüz |
| threading | Arka plan işlemleri |
| shutil / os | Dosya kopyalama ve dosya sistemi |
| webbrowser | Sosyal medya bağlantıları |
| PyInstaller | EXE paketleme (yalnızca derleme için) |

<details>
<summary><b>Sınıf yapısı: <code>DosyaDuzenleyici</code></b></summary>

| Metot | Görev |
|---|---|
| `arayuz_olustur()` | Arayüz elemanları |
| `sosyal_medya_olustur()` | Sosyal medya butonları |
| `sosyal_medya_ac()` | Bağlantı açma |
| `klasor_sec()` | Klasör seçimi |
| `duzenlemeyi_baslat()` | İşlemi başlatma |
| `duzenle()` | Ana düzenleme mantığı |
| `islemi_bitir()` | İşlemi sonlandırma |
| `basari_mesaji_goster()` | Başarı penceresi |
| `kullanim_kilavuzu_goster()` | Kullanım kılavuzu |
| `guvenli_cikis()` | Onaylı çıkış |

</details>

---

## ❓ Sık Sorulan Sorular

<details>
<summary><b>Dosyalarım silinir mi?</b></summary>

Hayır. Dosyalar silinmez, kopyalanır; orijinalleri yerinde kalır.
</details>

<details>
<summary><b>Alt klasörlerdeki dosyalar da düzenlenir mi?</b></summary>

Hayır. Yalnızca seçilen klasörün birinci seviyesindeki dosyalar işlenir.
</details>

<details>
<summary><b>İşlemi geri alabilir miyim?</b></summary>

Orijinal dosyalar yerinde kaldığı için `Düzenleme/` klasörünü silmeniz yeterlidir.
</details>

<details>
<summary><b>Çok sayıda dosyada çalışır mı?</b></summary>

Evet, 10.000+ dosyada işlem biraz zaman alabilir. İlerlemeyi işlem günlüğünden izleyebilirsiniz.
</details>

<details>
<summary><b>EXE'yi nereye koymalıyım?</b></summary>

İstediğiniz yere. Düzenlenecek klasörü uygulama içinden seçersiniz.
</details>

---

## 🤝 Katkıda Bulunma

1. Depoyu fork'layın.
2. Dal oluşturun: `git checkout -b ozellik/yeni-ozellik`
3. Yeni özellik ve geliştirmelerinizi gerçekleştirin.
4. Commit edin: `git commit -m "feat: A, B ve C özellikleri eklendi, D ve E alanlarında geliştirmeler yapıldı."`
5. Push edip **Pull Request** açın.

Hata ve öneriler için [Issues](https://github.com/EnginArslan49/ucretsiz-dosya-duzenleyici/issues) sayfasını kullanın.

---

## 📄 Lisans

Bu proje **MIT Lisansı** ile lisanslanmıştır. © 2026 Engin ARSLAN

---

## 📞 İletişim

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-EnginArslan49-333333?style=for-the-badge&logo=github&logoColor=white)](https://github.com/EnginArslan49?tab=repositories)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Engin_Arslan-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/engin-arslan-49e04/)
[![Instagram](https://img.shields.io/badge/Instagram-49engn04-E1306C?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/49engn04)
[![YouTube](https://img.shields.io/badge/YouTube-@ramkafe-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@ramkafe)

<br/>

**⭐ Projeyi faydalı bulduysanız yıldız vermeyi unutmayın! ⭐**

**Engin ARSLAN tarafından ❤️ ile geliştirilmiştir.**

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=120&section=footer" width="100%" alt=""/>

</div>
