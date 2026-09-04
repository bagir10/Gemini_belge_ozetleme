Gemini API ile Belge Özetleme

Bu proje, verilen bir PDF dosyasındaki metni okuyarak Google Gemini API aracılığıyla yapılandırılmış Türkçe bir belge özeti üretir.

Kurulum
1. Gerekli kütüphaneleri yükleyin:
   pip install -r requirements.txt

2. Ana dizinde `.env` dosyası oluşturup Gemini API anahtarınızı ekleyin:
   GEMINI_API_KEY=api_anahtariniz
   GEMINI_MODEL=gemini-3.6-flash
Çalıştırma
python Baghir_Asadullayev_gemini_belge_ozetleme.py
