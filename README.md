# Oscloud - Docker Tabanlı OSINT Aracı
Oscloud, Açık Kaynak İstihbarat (OSINT) araştırmaları için geliştirilmiş bir Docker tabanlı araçtır. Araç, kullanıcıya izole ve temiz bir ortam sunarak güvenli bir şekilde bilgi toplama işlemlerini gerçekleştirir.

## Özellikler
- **İzolasyon**: Docker konteynerleri sayesinde sistem bağımsız ve temiz bir çalışma alanı sağlar.  
- **Kolay Kullanım**: Karmaşık kurulum gerektirmez; Docker komutları ile hızlıca çalıştırılabilir.  
- **Hedef Odaklı Analiz**: `TARGET` ortam değişkeni ile belirlenen hedef üzerinde bilgi toplama imkanı sunar.  
- **Sonuç Kaydı**: Tüm veriler `output.txt` dosyasına kaydedilir ve kolayca incelenebilir.

## Kullanım Alanları
- **Şirket Araştırmaları**: Kurumsal bilgiler ve analizler için.  
- **Web Güvenlik Analizi**: Web sitelerinin teknolojik yapısını ve güvenlik durumunu incelemek için.  
- **Kişisel OSINT Çalışmaları**: Açık kaynaklardan kişi veya organizasyonlarla ilgili veri toplamak için.

## Teknolojiler
- **Docker** (v20.10.0) – İzole çalışma ortamı sağlamak için.  
- **Ubuntu** (v20.04) – Konteynerlerin temel işletim sistemi.  
- **WhatWeb** (v0.5.0) – Web sitelerinin teknik analizleri için.  
- **Python ve Ruby** – Araç içi programlama dilleri.

## Kurulum ve Kullanım
Docker sisteminizde kurulu olmalıdır. Yüklü değilse [Docker resmi sitesinden](https://www.docker.com/get-started) yükleyebilirsiniz.
Projeyi indirmek ve çalıştırmak için tek bir akış:
```bash
git clone https://github.com/SuhedaTaspinar/Oscloud.git
cd Oscloud
docker build -t oscloud .
docker run --rm -e TARGET=example.com oscloud
