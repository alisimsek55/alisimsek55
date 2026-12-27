<p align="center"><img src="assets/hero.webp" width="100%" alt="Ali Şimşek, Yazılım Mühendisliği öğrencisi. TAYGUN uçağı 501 parçasına ayrılıp yeniden birleşiyor."></p>

<p align="center">
  OSTİM Teknik Üniversitesi 4. sınıf Yazılım Mühendisliği öğrencisiyim (Ankara, mezuniyet 2027).<br>
  <b>Yazılım stajlarına ve yeni mezun pozisyonlarına açığım.</b>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/ali-%C5%9Fim%C5%9Fek-701a88294">LinkedIn</a> ·
  <a href="https://github.com/PX4/PX4-Autopilot/issues/30130">PX4 hata raporum</a> ·
  <a href="https://launchpad-cyan-nu.vercel.app">Launchpad demosu</a> ·
  <a href="https://github.com/alisimsek55">English</a>
</p>

## TAYGUN, sabit kanatlı İHA

Bitirme ve TEKNOFEST ekip projemiz. Ben uçuş simülasyonu ve yazılım entegrasyonu tarafındayım.

<!-- film -->

https://github.com/user-attachments/assets/d2413629-fadf-4f3b-bbf5-0b66458a3ad3

<!-- /film -->

<sub>TAYGUN filmi: 79 saniye, 1080p, sesli. CAD modelinin Blender render'ı, uçuş görüntüsü değil.</sub>

- **Açık kaynak otopilot PX4'te bir hata buldum.** v1.18.0'da Mission modundan Offboard'a geçen sabit kanatlı uçak, enlem 0 boylam 0 noktasından gelen bir çizgiyi izliyordu. Nedenini bulup üç simülasyon loguyla bildirdim; başka bir katkıcının düzeltmesi [PX4'ün ana koduna alındı](https://github.com/PX4/PX4-Autopilot/pull/30271) ([raporum](https://github.com/PX4/PX4-Autopilot/issues/30130)). [Küçük bir C++ testi](https://github.com/alisimsek55/px4-log-regression) artık bu hatayı uçuş logunda yakalıyor ve hata koduyla çıkıyor.
- **800'den fazla otomatik Python testi**, uçuş yazılımına her push'ta CI'da çalışıyor.
- **PX4, Gazebo ve QGroundControl MAVLink üzerinden birlikte çalışıyor**; kalkış, eve dönüş ve iniş senaryolarını simülasyonda test ettim.
- **Kamera görüntüsünü Python'da işliyorum**: Gazebo'daki sanal hedefle algılama ve takip denemeleri.

<table>
  <tr>
    <td width="33%"><img src="https://raw.githubusercontent.com/alisimsek55/TAYGUN-Portfolio/main/media/flight-controller.webp" alt="Cube Orange+ uçuş kontrolcüsü"></td>
    <td width="33%"><img src="https://raw.githubusercontent.com/alisimsek55/TAYGUN-Portfolio/main/media/airframe.webp" alt="Gövde halkalarının içinden geçiş"></td>
    <td width="33%"><img src="https://raw.githubusercontent.com/alisimsek55/TAYGUN-Portfolio/main/media/motor.webp" alt="Birleşen fırçasız motor"></td>
  </tr>
  <tr>
    <td align="center"><sub>Cube Orange+ uçuş kontrolcüsü</sub></td>
    <td align="center"><sub>Gövde halkalarının içinden</sub></td>
    <td align="center"><sub>Fırçasız motor</sub></td>
  </tr>
</table>

`PX4 SITL` `Gazebo` `ROS 2` `MAVLink` `QGroundControl` `Python` `C++` `OpenCV`  
**[TAYGUN reposuna bak](https://github.com/alisimsek55/TAYGUN-Portfolio)** (uçuş kodu ekibin özel reposunda)

## 3. Kat, üniversitemin gezilebilir 3B modeli

<!-- okul-film -->

<a href="https://github.com/alisimsek55/okul-3b/releases/tag/film"><img src="assets/okul-film.jpg" width="100%" alt="3. Kat filmini izle: TAYGUN 3B atriyumda halkadan geçiyor"></a>

<!-- /okul-film -->

<sub>3. Kat filmi: 88 saniye, 1080p, sesli. Gerçek çekimle açılır, sonra 3B modele geçer. [Tam kalite](https://github.com/alisimsek55/okul-3b/releases/tag/film)</sub>

OSTİM Teknik Üniversitesi'nin en üst katı, tarayıcıda gezilir. Kurulum gerekmez. Üç kişilik ekip projemiz.

- **Bir yürüyüşten bir kat:** 360° kamerayla tek seferde çekilen 12 dk 40 sn'lik görüntüden 1.732 kamera konumu çıktı. Ölçülü yüzey modeli bunlara göre kuruldu, gerçek fotoğraflarla kaplandı.
- **Yürü:** dersliklerde, koridorlarda ve atriyumda gez ya da haritadan ışınlan.
- **TAYGUN ile uç:** İHA'mızla 38 halkadan geçerek bütün katı dolaş.
- **Afiş gizemini çöz:** 11 afişin her birinde bir harf saklı.
- **Bölge bölge yüklenir:** bilgisayarda da telefonda da hepsi bir anda inmez.

`PlayCanvas` `WebGL 2` `JavaScript` `Python` `Blender`
**[3B modeli aç](https://alisimsek55.github.io/okul-3b/)** (en iyisi bilgisayarda)

## Launchpad, token çıkarma platformu

[![CI](https://github.com/alisimsek55/launchpad/actions/workflows/ci.yml/badge.svg)](https://github.com/alisimsek55/launchpad/actions/workflows/ci.yml)

<a href="https://launchpad-cyan-nu.vercel.app"><img src="https://raw.githubusercontent.com/alisimsek55/launchpad/main/docs/screenshots/demo.gif" width="100%" alt="Launchpad demosu: token çıkarma ve bonding curve üzerinde alım satım"></a>

Akıllı sözleşmeler, indexer ve alım satım arayüzü; Robinhood Chain testnet'inde canlı.

- **Son alım gerçek piyasayı açıyor.** Tek işlem eğriyi dolduruyor, Uniswap v3 pozisyonunu açıp kilitliyor; tokenı çıkaran kişi likiditeyi çekemiyor.
- **Bu adımı kalıcı olarak engelleyebilecek bir saldırıyı kapattım**, ardından onu rastgele fiyat manipülasyonlarıyla sınayan bir [fuzz testi](https://github.com/alisimsek55/launchpad/blob/main/packages/contracts/test/Manipulation.t.sol) yazdım.
- **Baştan indekslemeyi yaklaşık 3 dakikaya indirdim**: gecikmeyi ölçtüm, servisi veritabanının yanına taşıdım ve blok başına yazmayı azalttım.

`Solidity` `Foundry` `TypeScript` `Next.js` `Ponder` `PostgreSQL`  
**[Kod](https://github.com/alisimsek55/launchpad)** · **[Canlı demo](https://launchpad-cyan-nu.vercel.app)** (testnet; ilk açılış bir dakika sürebilir)

## Görüntü işleme

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/alisimsek55/el-yuz-takibi">El ve yüz takibi</a></h3>
      <p>Webcam'den el ve yüz noktalarını gerçek zamanlı izleyen masaüstü uygulaması. Sinir ağları ayrı iş parçacığında çalışıyor, eskiyen kareler atlanıyor; pencere donmuyor. Testleri kamera gerektirmiyor.</p>
      <p><code>Python</code> <code>OpenCV</code> <code>MediaPipe</code></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/alisimsek55/bean-leaf-disease-cnn"><img src="assets/bean.jpg" alt="Arka plan silinmeden önce ve sonra fasulye yaprakları"></a>
      <h3><a href="https://github.com/alisimsek55/bean-leaf-disease-cnn">Fasulye yaprağı hastalık CNN'i</a></h3>
      <p>Sıfırdan kurulmuş 16 katmanlı ağ. Doğrulamada %97,6'ya ulaşınca nedenini kontrol deneyleriyle araştırdım. Ağ kısmen fotoğrafın hangi kaynaktan geldiğini öğrenmiş; kanıtı README'de.</p>
      <p><code>PyTorch</code> <code>OpenCV</code> <code>scikit-learn</code></p>
    </td>
  </tr>
</table>

## Hakkımda

<p align="center"><img src="assets/terminal.svg?v=4" width="100%" alt="Terminal kartı: siyah kedimin ASCII çizimi ve kısa özet"></p>

Her gün yapay zekâ destekli geliştirme (Claude Code) kullanıyorum ve işimi test ve CI ile güvenceye alıyorum.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/languages-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/languages-light.svg">
  <img src="assets/languages-light.svg" width="480" alt="Herkese açık repolarımdaki diller">
</picture>
