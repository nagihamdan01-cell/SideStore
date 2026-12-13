#!/usr/bin/env python3
"""Replace English interface texts with Arabic. Run from the SideStore repo root."""
import glob, html, re
from xml.sax.saxutils import quoteattr

T = """10 App IDs|10 معرّفات تطبيقات
ACCOUNT|الحساب
APPLE ID|حساب Apple
Add Source|إضافة مصدر
All Apps|كل التطبيقات
All News|كل الأخبار
Allow Siri To Refresh Apps…|السماح لـ Siri بتجديد التطبيقات…
Anisette Servers|خوادم Anisette
App IDs|معرّفات التطبيقات
App IDs Description|وصف معرّفات التطبيقات
Apps Refresh Automatically|تُجدَّد التطبيقات تلقائيًا
Apps are refreshed in the background while you are on SideStore VPN!|تُجدَّد التطبيقات في الخلفية أثناء اتصالك بـ SideStore VPN!
Asset Designer|مصمم العناصر الرسومية
Background Refresh|التجديد في الخلفية
Backup & Restore|النسخ الاحتياطي والاستعادة
Become a patron!|كن داعمًا!
Beta Updates Track|مسار التحديثات التجريبية
Browse|تصفّح
Browse and download apps directly from SideStore.|تصفّح التطبيقات ونزّلها مباشرة من SideStore.
Certificate Management|إدارة الشهادات
Change App Icon|تغيير أيقونة التطبيق
Clear Data Cache…|مسح البيانات المؤقتة…
Close|إغلاق
Connect to Wi-Fi and VPN|اتصل بشبكة Wi-Fi وVPN
Connection Config|إعدادات الاتصال
Could not connect to SideStore.|تعذّر الاتصال بـ SideStore.
Date|التاريخ
Description|الوصف
Developer|المطور
Developer Options|خيارات المطور
Developer Portal Services|خدمات بوابة المطورين
Developers|المطورون
Disable App Limit|تعطيل حد التطبيقات
Disable Idle Timeout|تعطيل مهلة الخمول
Download Apps|تنزيل التطبيقات
Email|البريد الإلكتروني
Enable Beta Updates|تفعيل التحديثات التجريبية
Enable LocalDevVPN and use Sidestore on the go.|فعّل LocalDevVPN واستخدم SideStore أينما كنت.
Error Code|رمز الخطأ
Error Description|وصف الخطأ
Error Log|سجل الأخطاء
Experimental Features|الميزات التجريبية
Follow SideStore for updates|تابع SideStore لمعرفة الجديد
Follow us on Instagram!|تابعنا على Instagram!
Follow us on Twitter!|تابعنا على Twitter!
Got it|حسنًا
Health Check|فحص السلامة
How it works|طريقة العمل
Installed|مثبّت
Launch SideStore|افتح SideStore
Leave SideStore running in the background on your idevice.|اترك SideStore يعمل في الخلفية على جهازك.
Licenses|التراخيص
My Apps|تطبيقاتي
Name|الاسم
Network Discovery (mDNS)|اكتشاف الشبكة (mDNS)
News|الأخبار
No Updates Available|لا توجد تحديثات
Off|متوقف
On|مفعّل
PASSWORD|كلمة المرور
Pairing File Management|إدارة ملف الاقتران
Permissions|الأذونات
Profiles Management|إدارة ملفات التعريف
Prompt AppExtns Customization|السؤال عن تخصيص ملحقات التطبيق
Refresh All|تجديد الكل
Refresh Attempts|محاولات التجديد
Resign Later|إعادة التوقيع لاحقًا
Resign Now|إعادة التوقيع الآن
Resign SideStore|إعادة توقيع SideStore
Reset Pairing File|إعادة تعيين ملف الاقتران
SIGN OUT|تسجيل الخروج
Select a Team|اختر فريقًا
Send Feedback|إرسال ملاحظات
Settings|الإعدادات
SideJITServer|خادم SideJITServer
Sign in|تسجيل الدخول
Sign in with Apple ID|تسجيل الدخول بحساب Apple
Sign in with your Apple ID to get started.|سجّل الدخول بحساب Apple للبدء.
Software Licenses|تراخيص البرمجيات
Sources|المصادر
Storage Explorer|مستعرض التخزين
Success|تم بنجاح
Support the team|ادعم الفريق
Support us|ادعمنا
Type|النوع
UI Designer|مصمم الواجهة
User Customizations|تخصيصات المستخدم
Version Notes|ملاحظات الإصدار
View App IDs|عرض معرّفات التطبيقات
View Error Log|عرض سجل الأخطاء
View Refresh Attempts|عرض محاولات التجديد
Welcome to SideStore.|مرحبًا بك في SideStore.
What's New|الجديد
Why do we need this?|لماذا نحتاج هذا؟"""
AR = dict(l.split("|", 1) for l in T.splitlines())

ATTR = re.compile(r' (text|title|placeholder|headerTitle|footerTitle)="([^"]*)"')
used = set()
def sub(m):
    key = html.unescape(m[2])
    if key not in AR:
        return m[0]
    used.add(key)
    return f" {m[1]}={quoteattr(AR[key])}"

files = [f for p in ("storyboard", "xib") for f in glob.glob(f"AltStore/**/*.{p}", recursive=True)
         if "/tvOS/" not in f]
assert files, "run from the SideStore repo root"
for f in files:
    s = open(f, encoding="utf-8").read()
    n = ATTR.sub(sub, s)
    if n != s:
        open(f, "w", encoding="utf-8").write(n)
print(f"translated {len(used)}/{len(AR)} strings")
print("not found:", sorted(set(AR) - used))

# Strings written inside SettingsViewController.swift
C = r"""ACCOUNT|الحساب
SIGN OUT|تسجيل الخروج
Sign Out|تسجيل الخروج
Sign in with your Apple ID to download apps from SideStore.|سجّل الدخول بحساب Apple لتنزيل التطبيقات من SideStore.
SUPPORT US|ادعمنا
Support the SideStore Team by following our socials or becoming a patron!|ادعم فريق SideStore بمتابعة حساباتنا أو بأن تصبح داعمًا!
REFRESHING APPS|تجديد التطبيقات
Enable Background Refresh to automatically refresh apps in the background when connected to Wi-Fi. \n\nEnable Disable Idle Timeout to allow SideStore to keep your device awake during a refresh or install of any apps.|فعّل التجديد في الخلفية لتجديد التطبيقات تلقائيًا عند الاتصال بشبكة Wi-Fi. \n\nفعّل تعطيل مهلة الخمول ليُبقي SideStore جهازك مستيقظًا أثناء تجديد التطبيقات أو تثبيتها.
DISPLAY|العرض
Personalize your SideStore experience by choosing an alternate app icon.|خصّص SideStore باختيار أيقونة بديلة للتطبيق.
TECHY THINGS|أمور تقنية
Free up disk space by removing non-essential data, such as temporary files and backups for uninstalled apps.|حرر مساحة التخزين بإزالة البيانات غير الضرورية مثل الملفات المؤقتة والنسخ الاحتياطية للتطبيقات غير المثبتة.
CREDITS|فريق العمل
ADVANCED SETTINGS|الإعدادات المتقدمة
BETA TESTING|الاختبار التجريبي
DIAGNOSTICS|التشخيص
Are you sure you want to sign out? You will no longer be able to install or refresh apps once you sign out.|هل تريد تسجيل الخروج؟ لن تتمكن من تثبيت التطبيقات أو تجديدها بعد ذلك.
Cancel|إلغاء
Are you sure you want to clear SideStore's cache?\n\nCache Size: %@|هل تريد مسح البيانات المؤقتة لـ SideStore؟\n\nالحجم: %@
Calculating…|جارٍ الحساب…
This will remove all temporary files as well as backups for uninstalled apps.|سيُحذف كل الملفات المؤقتة والنسخ الاحتياطية للتطبيقات غير المثبتة.
Clear Cache|مسح البيانات المؤقتة
Unable to Clear Cache|تعذّر مسح البيانات المؤقتة
Cannot Send Mail|تعذّر إرسال البريد
Network Discovery|اكتشاف الشبكة
Backup & Restore|النسخ الاحتياطي والاستعادة
User Customizations|تخصيصات المستخدم
Developer Options|خيارات المطور
Experimental Features|الميزات التجريبية"""

path = "AltStore/Settings/SettingsViewController.swift"
s = open(path, encoding="utf-8").read()
missing = []
for line in C.splitlines():
    en, ar = line.split("|", 1)
    old = f'NSLocalizedString("{en}"'
    if old not in s:
        missing.append(en)
    s = s.replace(old, f'NSLocalizedString("{ar}"')
s, n = re.subn(r'"""\s*Opt in for beta testing.*?"""',
               lambda m: r'"فعّل الاختبار التجريبي لتصلك التحديثات المنتظمة وتعاين الإصدارات القادمة مبكرًا.\n\nهذه الإصدارات تجريبية وقد تكون غير مستقرة أو تتعطل فجأة."',
               s, flags=re.S)
open(path, "w", encoding="utf-8").write(s)
print("code strings not found:", missing, "| beta footer:", n)
