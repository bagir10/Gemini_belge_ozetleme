"""
pip install google-genai python-dotenv ile gerekli kütüphaneleri yükledim ve onlari import ettim. dotenv ile api key ve model ayarlarını okudum. gemini client nesnesi oluşturdum. JSON çıktı şemasını tanımladım. Sistem mesajını ve model parametrelerini hazırladım. Kullanıcıdan müşteri yorumu aldım. Gemini API'ye structured output isteği gönderdim. JSON cevabını terminale yazdırdım. Token kullanımını ve tahmini maliyeti hesapladım.
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types ile import ettim. load_dotenv() ile .env dosyasını yükledim. api_key ve model_name değişkenlerini os.getenv() ile okudum.
pip install pypdf ile gerekli kütüphaneyi yükledim.
from pathlib import Path
from pypdf import PdfReader
from pypdf.errors import PdfReadError ile import ettim. Path ile dosya yolunu belirledim. PdfReader ile PDF dosyasını okudum. PdfReadError ile hata yakaladım.

"""
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")
if not api_key:
    print("Hata: GEMINI_API_KEY bulunamadı. Lütfen .env dosyanızı kontrol edin.")
    exit(1)
client = genai.Client(api_key=api_key)
from pathlib import Path
from pypdf import PdfReader
from pypdf.errors import PdfReadError
pdf_yolu=Path("Qarabağ Universiteti.pdf")
pdf_metni=""
if not pdf_yolu.exists():
    print(f"Hata: '{pdf_yolu}' adında bir dosya bulunamadı. Lütfen dosya yolunu kontrol edin.")
    exit(1)
try:
    reader=PdfReader(pdf_yolu)
    for sayfa in reader.pages:
        metin=sayfa.extract_text()
        if metin:
            pdf_metni+=metin+"\n"

    if not pdf_metni.strip():
        print("Hata: PDF dosyası başarıyla açıldı ancak içinde okunabilir metin bulunamadı (taranmış resim olabilir).")
        exit(1)

except PdfReadError:
    print("Hata: PDF dosyası bozuk veya geçersiz bir formatta olduğu için okunamadı.")
    exit(1)
except Exception as e:
    print(f"Beklenmeyen bir hata oluştu: {e}")
    exit(1)

sistem_talimati="""
Sen profesyonel bir belge analiz uzmanısın.
Sana verilen metni dikkatlice incele ve Türkçe olarak şu 4 başlık altında net bir özet çıkar:
1. Belgenin kısa amacı
2. Ana maddeler
3. Önemli sonuçlar veya kararlar
4. Varsa dikkat edilmesi gereken noktalar
"""
config=types.GenerateContentConfig(
    system_instruction=sistem_talimati,
    temperature=0.2,
    top_p=0.7,
    top_k=40,
    max_output_tokens=2048
)
kullanici_istegi=(f"Aşağıdaki belgeyi belirlenen başlıklara göre özetle:\n\n{pdf_metni}")

response=client.models.generate_content(
    model=model_name,
    contents=kullanici_istegi,
    config=config
)
print("BELGE ÖZETİ")
print("-----------")
if response.text:
    print(response.text)
else:
    print("Xəbərdarlıq: Model boş cavab qaytardı!")
    # Bloklanma səbəbini görmək üçün:
    if response.candidates:
        print("Bitiş səbəbi (finish_reason):", response.candidates[0].finish_reason)
INPUT_PRICE_PER_1M_TOKEN = 0.075 # USD / 1M input token
OUTPUT_PRICE_PER_1M_TOKEN = 0.3 # USD / 1M output token

usage = response.usage_metadata

input_tokens = usage.prompt_token_count
output_tokens = usage.candidates_token_count
total_tokens = usage.total_token_count

input_cost = (input_tokens / 1000000) * INPUT_PRICE_PER_1M_TOKEN
output_cost = (output_tokens / 1000000) * OUTPUT_PRICE_PER_1M_TOKEN
total_cost = input_cost + output_cost

print("Token Kullanımı: ")
print(f"    Giriş Token: {input_tokens}")
print(f"    Çıkış Token: {output_tokens}")
print(f"    Toplam Token: {total_tokens}")

print("Token Maliyeti: ")
print(f"    Giriş Maliyeti: {input_cost}")
print(f"    Çıkış Maliyeti: {output_cost}")
print(f"    Toplam Maliyeti: {total_cost}")
"""
gemini 2.5 islemedeiyi ucun gemini-3.6-flash modelini kullandım.
 """