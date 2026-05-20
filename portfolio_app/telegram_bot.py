import requests
from django.conf import settings
import json
import traceback

def send_telegram_notification(booking):
    """
    Telegram kanaliga yangi bron haqida xabar yuborish
    """
    try:
        print("\n" + "="*50)
        print("📨 TELEGRAM XABAR YUBORISH BOSHLANDI")
        print("="*50)
        
        # 1. Sozlamalarni tekshirish
        print(f"1. Sozlamalarni tekshirish...")
        
        if not settings.TELEGRAM_BOT_TOKEN:
            print("   ❌ TELEGRAM_BOT_TOKEN topilmadi")
            print("   ℹ️  settings.TELEGRAM_BOT_TOKEN:", settings.TELEGRAM_BOT_TOKEN)
            return False
        
        if not settings.TELEGRAM_CHAT_ID:
            print("   ❌ TELEGRAM_CHAT_ID topilmadi")
            print("   ℹ️  settings.TELEGRAM_CHAT_ID:", settings.TELEGRAM_CHAT_ID)
            return False
        
        # Token va Chat ID ni qisqartirilgan shaklda ko'rsatish (xavfsizlik uchun)
        token_preview = settings.TELEGRAM_BOT_TOKEN[:10] + "..." if settings.TELEGRAM_BOT_TOKEN else "None"
        print(f"   ✅ Bot token: {token_preview}")
        print(f"   ✅ Chat ID: {settings.TELEGRAM_CHAT_ID}")
        
        # 2. Xabar matnini tayyorlash
        print(f"\n2. Xabar matnini tayyorlash...")
        
        # Muddatni formatlash
        deadline_text = "Kelishiladi"
        if booking.deadline:
            try:
                deadline_text = booking.deadline.strftime('%Y-%m-%d')
            except:
                deadline_text = str(booking.deadline)
        
        # Tavsifni cheklash (300 ta belgidan oshmasin)
        description = booking.description
        if len(description) > 300:
            description = description[:297] + "..."
        
        message = f"""
🚀 *YANGI LOYIHA BRON QILINDI*

👤 *Mijoz:* {booking.full_name}
📧 *Email:* `{booking.email}`
📞 *Telefon:* `{booking.phone}`

📋 *Loyiha turi:* {booking.project_type}
💰 *Byudjet:* {booking.budget if booking.budget else 'Kelishiladi'}
📅 *Muddat:* {deadline_text}

📝 *Loyiha tavsifi:*
{description}

⏰ *Bron vaqti:* {booking.created_at.strftime('%Y-%m-%d %H:%M')}
🆔 *Bron ID:* `{booking.id}`
        """
        
        print(f"   ✅ Xabar tayyorlandi")
        print(f"   📊 Xabar uzunligi: {len(message)} belgi")
        
        # 3. Telegram API ga so'rov yuborish
        print(f"\n3. Telegram API ga so'rov yuborish...")
        
        url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
        
        payload = {
            'chat_id': settings.TELEGRAM_CHAT_ID,
            'text': message,
            'parse_mode': 'Markdown',
            'disable_web_page_preview': True
        }
        
        print(f"   🔗 URL: {url[:50]}...")
        print(f"   📦 Payload tayyor")
        
        # 4. So'rovni yuborish
        print(f"\n4. So'rovni yuborish...")
        try:
            response = requests.post(url, json=payload, timeout=30)
            print(f"   ✅ So'rov yuborildi")
            print(f"   📊 Status code: {response.status_code}")
            
            # 5. Javobni tekshirish
            print(f"\n5. Javobni tekshirish...")
            result = response.json()
            
            if response.status_code == 200 and result.get('ok'):
                print(f"   ✅ Xabar muvaffaqiyatli yuborildi!")
                print(f"   📨 Message ID: {result['result']['message_id']}")
                print("="*50)
                print("✅ TELEGRAM XABARI MUVAFFAQIYATLI YUBORILDI")
                print("="*50 + "\n")
                return True
            else:
                print(f"   ❌ Telegram API xatolik qaytardi:")
                print(f"   📄 Error code: {result.get('error_code', 'Noma\'lum')}")
                print(f"   📝 Description: {result.get('description', 'Noma\'lum xato')}")
                print(f"   🔍 Full response: {json.dumps(result, indent=2)}")
                print("="*50)
                print("❌ TELEGRAM XABARI YUBORILMADI")
                print("="*50 + "\n")
                return False
                
        except requests.exceptions.Timeout:
            print(f"   ❌ Timeout: Telegram API ga ulanish vaqti tugadi (30 soniya)")
            print("="*50)
            print("❌ TELEGRAM XABARI YUBORILMADI (Timeout)")
            print("="*50 + "\n")
            return False
        except requests.exceptions.ConnectionError:
            print(f"   ❌ Connection Error: Internet aloqasi yo'q")
            print("="*50)
            print("❌ TELEGRAM XABARI YUBORILMADI (Connection Error)")
            print("="*50 + "\n")
            return False
            
    except Exception as e:
        print(f"   ❌ Kutilmagan xatolik: {str(e)}")
        print(f"   🔍 Traceback:")
        traceback.print_exc()
        print("="*50)
        print("❌ TELEGRAM XABARI YUBORILMADI (Exception)")
        print("="*50 + "\n")
        return False