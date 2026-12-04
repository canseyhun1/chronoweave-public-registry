# CHRONOWEAVE · EXPERIMENT 003
## Public Registry Snapshot / Ortak Dijital Tarih Sicili

Bu paket, Deney 002'de yerel tarayıcıda oluşturulan kayıt defterini herkese açık, salt-okunur bir web görünümüne taşımak için hazırlandı. `source/registry-export-original.json` kullanıcının yüklediği orijinal dışa aktarımı saklar. `registry.json` yalnızca üst düzey `visibility` açıklaması netleştirilmiş yayın kopyasıdır; iki kayıt nesnesinin alanları ve `record_hash` değerleri korunmuştur.

### Bu sürüm ne yapar?
- `registry.json` içindeki aynı iki kaydı herkese gösterir (site yayınlandıktan sonra).
- Kayıtları beyan edilen tarihsel konumlarına göre sıralar.
- Her kaydın gerçek kayıt zamanını ayrıca gösterir.
- Her kaydın SHA-256 hash'ini ve önceki kayıt bağlantısını tarayıcıda yeniden hesaplayarak kontrol eder.
- JSON kayıt defterini ve Deney 001 kanıt dosyalarını indirmeye açar.
- `verify_registry.py` ile bilgisayarda çevrimdışı doğrulama sağlar.

### Bu sürüm ne yapmaz?
- Kayıtları kendiliğinden geçmişte gerçekleşmiş olaylara dönüştürmez.
- YouTube, Google veya başka mevcut platformların kendi kayıtlarını değiştirmez.
- Çok yazarlı bir veritabanı veya bağımsız doğrulayıcı konsensüsü değildir.
- Bir kayıt yayınlandığında tüm internetin onu tarihsel gerçek kabul ettiği anlamına gelmez.

Bu sürüm **ortak erişilebilir bir yayın kopyası** oluşturur. Site internete dağıtıldığında herkes aynı `registry.json` dosyasını indirebilir ve aynı hash denetimini yapabilir. Bununla birlikte yayın tek bir depo/hosting hesabı tarafından yönetilir; bu nedenle henüz merkeziyetsiz konsensüs değildir.

## Yerel önizleme

Python 3.13 kuruluysa bu klasörde PowerShell açıp çalıştır:

```powershell
py -3.13 -m http.server 8000
```

Tarayıcıda `http://localhost:8000` adresini aç. HTML içindeki gömülü kayıtlar nedeniyle `index.html` dosyasını çift tıklayarak da görüntüleyebilirsin; ancak doğrulama ve JSON indirme için yerel sunucu önerilir.

## GitHub Pages ile yayınlama (önerilen uzun vadeli yol)

1. GitHub'da `chronoweave-public-registry` adlı **public** bir depo oluştur.
2. Bu klasörün içindeki tüm dosyaları deponun kök dizinine yükle. `index.html` kök dizinde kalmalı.
3. Depoda **Settings → Pages** bölümüne gir.
4. **Build and deployment → Deploy from a branch** seç.
5. Branch olarak `main`, klasör olarak `/ (root)` seçip kaydet.
6. GitHub Pages adresini oluşturduğunda siteyi ve `registry.json` dosyasını başka bir cihazdan açarak test et.

GitHub Pages, public depolardaki statik dosyaları yayımlayabilir. Site internete açık olur; depoda hassas veri bulundurma.

## Cloudflare Pages ile hızlı yayın alternatifi

Cloudflare Dashboard → **Workers & Pages → Create application → Get started → Drag and drop your files** yoluyla bu klasörü veya ZIP paketini yükleyebilirsin. Proje `<proje-adı>.pages.dev` adresinde yayımlanır. Önemli: Cloudflare'ın Direct Upload projesi sonradan Git integration'a dönüştürülemez; ileride Git tabanlı otomatik yayın isteyebileceğimiz için GitHub Pages bu araştırma için daha esnek ana seçenek.

## Yayınlamadan önce doğrula

```powershell
py -3.13 .\verify_registry.py
```

Beklenen çıktı `REGISTRY CHECK: PASS` ve iki kaydın da hash zincirinin geçerli olmasıdır. Dosya SHA-256 değeri `publication_manifest.json` içinde bulunur.

## Sürüm politikası

- Yayınlanan bir snapshot sessizce değiştirilmez.
- Yeni kayıt eklenince yeni sürüm dosyası üretilir; eski snapshot `snapshots/` altında korunur.
- Hatalı kayıt silinmek yerine yeni bir düzeltme/iptal kaydıyla açıklanır.
- Her yayımlanan `registry.json` sürümüne ayrı OpenTimestamps kanıtı alınır.
- İleride en az iki bağımsız ayna ve imzalı doğrulayıcılar eklenmeden “konsensüs” veya “değiştirilemez kamu sicili” iddiası kullanılmaz.

## Deney 003 kayıt defteri zaman damgası

`evidence/CHRONOWEAVE-EXP003-REGISTRY-COMPLETE.ots`, bu paketteki tam `registry.json` dosyasının SHA-256 parmak izine (c231bd2edc0d00e5c1ac3a903edcb3e060efef82c4a8c286b6d0cbd5271262a4) ait OpenTimestamps kanıtıdır. Kullanıcının OpenTimestamps istemcisi `Success! Timestamp complete` sonucunu vermiştir. Bu, kanıtın Bitcoin blokzinciri zaman damgası yoluna tamamlandığını gösterir; ancak yerel Bitcoin Core düğümüyle bağımsız tam doğrulama henüz yapılmamıştır. Kanıt dosyası `evidence/` klasöründen indirilebilir.

Bu zaman damgası `registry.json` dosyasını mühürler; `publication_manifest.json`, HTML sayfası veya bütün ZIP paketini mühürlemez. Registry dosyası değişirse bu kanıt yeni registry sürümünü kapsamaz.

## Deney 001 kanıtının anlamı

`evidence/CHRONOWEAVE-EXP001-COMPLETE.ots`, `evidence/anchor_manifest.json` dosyasının SHA-256 parmak izine ait tamamlanmış OpenTimestamps kanıtıdır. Kanıt, nesnenin en geç Bitcoin blok 978677'nin oluşturulduğu sırada mevcut olduğunu destekler. 2018'de var olduğunu kanıtlamaz ve 2018 Bitcoin bloğuna veri yazmaz. Tam bağımsız doğrulama için OpenTimestamps istemcisi ve Bitcoin blok başlığı doğrulaması kullanılmalıdır.
