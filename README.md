<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=220&section=header&text=Dosya%20D%C3%BCzenleyici&fontSize=55&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=%C3%9Ccretsiz%20Masa%C3%BCst%C3%BC%20Uygulamas%C4%B1&descAlignY=58" width="100%" alt="Dosya Düzenleyici"/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&duration=3000&pause=800&color=2F81F7&center=true&vCenter=true&width=650&lines=%F0%9F%93%81+Da%C4%9F%C4%B1n%C4%B1k+klas%C3%B6rleri+d%C3%BCzenleyin;%F0%9F%94%8D+%C3%96nce+%C3%B6nizleyin%2C+sonra+ba%C5%9Flat%C4%B1n;%F0%9F%9B%A1%EF%B8%8F+Kopyalay%C4%B1n+veya+ta%C5%9F%C4%B1y%C4%B1n;%F0%9F%93%A6+S%C4%B1f%C4%B1r+harici+ba%C4%9F%C4%B1ml%C4%B1l%C4%B1k" alt="Özellik tanıtımı"/>

<br/>

![Python](https://img.shields.io/badge/Python-3.7%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-2EA44F?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-F1C40F?style=for-the-badge)
![Version](https://img.shields.io/badge/S%C3%BCr%C3%BCm-1.2.0-orange?style=for-the-badge)

[![v1.2.0 İndir](https://img.shields.io/badge/%E2%AC%87%EF%B8%8F_%C4%B0ndir-v1.2.0-2EA44F?style=for-the-badge)](https://github.com/EnginArslan49/ucretsiz-dosya-duzenleyici/releases/tag/v1.2.0)

**[Yenilikler](#-v120-yenilikleri)** •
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

**Dosya Düzenleyici**, karışık bir klasördeki dosyaları **uzantılarına göre** gruplandırır ve seçtiğiniz konumda `Dosya Düzenleyici - Engin ARSLAN` klasörü altında toplar.

> 💡 İndirilenler klasörünüz dağınıksa veya fotoğraf, video ve belgeleriniz birbirine karıştıysa birkaç tıklamayla düzenleyin.

---

## 🆕 v1.2.0 Yenilikleri

- 🔍 İşlem öncesi **önizleme**
- 🔀 **Kopyala / Taşı** seçimi ve taşıma için sorumluluk onayı
- 📂 Seçilebilir **kayıt konumu** (varsayılan: Masaüstü)
- 🚫 Açılır menüden **uzantı hariç tutma**
- 📊 **İlerleme çubuğu** ve **iptal** seçeneği
- 🖥️ Yatay arayüz ve ekran ortasında açılan pencereler
- 💬 Sade Türkçe **hata mesajları**
- 🛠️ Arayüz kararlılığı ve hata yönetimi iyileştirmeleri

---

## ✨ Özellikler

| 🗂️ Düzenleme | 🎨 Kullanım Deneyimi | 🔒 Güvenlik |
|---|---|---|
| Uzantıya göre otomatik klasörleme | Yatay Tkinter arayüzü | Varsayılan işlem: Kopyala |
| Uzantısız dosyalar için `uzantisiz/` | Önizleme ve ilerleme takibi | Taşıma öncesi onay |
| `.JPG` ve `.jpg` aynı klasöre gider | Canlı işlem günlüğü | Üzerine yazmak yerine numaralandırma |
| Uzantı hariç tutma | Entegre kullanım kılavuzu | Gizli, sistem, kısayol ve geçici dosyalar atlanır |
| Yalnızca birinci seviye dosyalar | Arayüz donmadan çalışır | İşlem sırasında çıkış engellenir |

---

## 🖼 Arayüz

<div align="center">

<img src="https://github.com/EnginArslan49/ucretsiz-dosya-duzenleyici/blob/master/v1.2.0/arayuzler/001-Aray%C3%BCz.png?raw=true" alt="Dosya Düzenleyici v1.2.0 arayüzü" width="800"/>

</div>

---

## 🚀 Kurulum

### Gereksinimler

| Gereksinim | Minimum | Önerilen |
|---|---|---|
| Python (yalnızca kaynak kod için) | 3.7 | 3.12 |
| İşletim sistemi | Windows 7 (Python 3.8'e kadar) | Windows 10/11 |

### Yöntem 1: Hazır EXE

[**v1.2.0 sayfasındaki**](https://github.com/EnginArslan49/ucretsiz-dosya-duzenleyici/releases/tag/v1.2.0) **Assets** bölümünden `.exe` dosyasını indirip çift tıklayın. **Python kurulumu gerekmez.**

> [!WARNING]
> İmzasız EXE dosyaları ilk çalıştırmada Windows SmartScreen uyarısı verebilir. Dosyayı bu depodan indirdiğinizden eminseniz **Ek bilgi → Yine de çalıştır** seçeneğini kullanın.

### Yöntem 2: Python ile çalıştırma

```bash
git clone https://github.com/EnginArslan49/ucretsiz-dosya-duzenleyici.git
cd ucretsiz-dosya-duzenleyici/v1.2.0
python "(v1.2.0)Dosya-Düzenleyici.py"
```

---

## 📖 Kullanım

```mermaid
flowchart LR
    A([📂 Kaynak Seç]) --> B([⚙️ Ayarla]) --> C([🔍 Önizle]) --> D([🗂️ Başlat]) --> E([📊 Sonuç])
```

1. **Gözat...** ile kaynak klasörü seçin. **Önizle** ve **Başlat** butonları görünür.
2. Kayıt konumunu belirleyin. Boş bırakırsanız Masaüstü kullanılır.
3. İsterseniz hariç tutulacak uzantıları işaretleyin.
4. **Kopyala** veya **Taşı** seçeneğini belirleyin.
5. **Önizle** ile planı kontrol edip **Başlat**'a basın. İşlemi **İptal** ile durdurabilirsiniz.
6. Sonuç ekranını inceleyin. **KAPAT** uygulamayı sonlandırır.

Ayrıntılı rehber için **❓ Nasıl Kullanılır** butonunu kullanın.

### Öncesi ve sonrası (Kopyala)

<table>
<tr><th>Kaynak klasör</th><th>Kayıt konumu</th></tr>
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
Masaüstü/
└── Dosya Düzenleyici - Engin ARSLAN/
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
py -3.12 -m pip install pyinstaller
py -3.12 -m PyInstaller --onefile --noconsole --clean --name "Dosya-Duzenleyici-v1.2.0" "(v1.2.0)Dosya-Düzenleyici.py"
```

Çıktı `dist/` klasöründe oluşur. Özel simge için `--icon ikon.ico` ekleyin.

<details>
<summary><b>Derleme parametreleri</b></summary>

| Parametre | Açıklama |
|---|---|
| `--onefile` | Tek `.exe` dosyası üretir |
| `--noconsole` | Konsol penceresi açmaz |
| `--clean` | Önceki derleme önbelleğini temizler |
| `--name` | Çıktı dosyasının adı |
| `--icon` | Özel simge ekler |

</details>

---

## ❓ Sık Sorulan Sorular

<details>
<summary><b>Dosyalarım silinir mi?</b></summary>

**Kopyala** seçeneğinde orijinaller yerinde kalır. **Taşı** seçeneğinde dosyalar kaynak klasörden alınıp kayıt konumuna aktarılır.
</details>

<details>
<summary><b>İşlemi geri alabilir miyim?</b></summary>

Otomatik geri alma yoktur. Kopyalamada orijinaller korunur; oluşan kopyaları silebilirsiniz. Taşımada dosyaları elle geri taşımanız gerekir. Çıktı klasörünü silmeden önce içinde taşınmış dosya olmadığından emin olun.
</details>

<details>
<summary><b>İptal edersem ne olur?</b></summary>

İşlenmekte olan dosya tamamlandıktan sonra işlem durur. O ana kadar aktarılan dosyalar kayıt konumunda kalır.
</details>

<details>
<summary><b>Alt klasörlerdeki dosyalar da düzenlenir mi?</b></summary>

Hayır. Yalnızca seçilen klasörün birinci seviyesindeki dosyalar işlenir.
</details>

---

## 🤝 Katkıda Bulunma

1. Depoyu fork'layın.
2. Dal oluşturun: `git checkout -b ozellik/yeni-ozellik`
3. Geliştirmelerinizi yapın.
4. Commit edin: `git commit -m "feat: yeni özellik eklendi"`
5. Push edip **Pull Request** açın.

Hata ve öneriler için [Issues](https://github.com/EnginArslan49/ucretsiz-dosya-duzenleyici/issues) sayfasını kullanın.

---

## ⚠️ Sorumluluk Reddi

Geliştirici, uygulamanın kullanımından doğabilecek veri kaybı veya dosya bozulmasından sorumlu değildir. Önemli dosyalarınızı yedekleyin.

---

## 📄 Lisans

Bu proje **MIT Lisansı** ile lisanslanmıştır. © 2026 Engin ARSLAN

---

## 📞 İletişim

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-EnginArslan49-333333?style=for-the-badge&logo=github&logoColor=white)](https://github.com/EnginArslan49?tab=repositories)
[![Instagram](https://img.shields.io/badge/Instagram-49engn04-E1306C?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/49engn04)
[![YouTube](https://img.shields.io/badge/YouTube-@ramkafe-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/@ramkafe)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Engin_Arslan-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/engin-arslan-49e04/)

<br/>

**⭐ Projeyi faydalı bulduysanız yıldız vermeyi unutmayın! ⭐**

**Engin ARSLAN tarafından ❤️ ile geliştirilmiştir.**

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=120&section=footer" width="100%" alt=""/>

</div>
