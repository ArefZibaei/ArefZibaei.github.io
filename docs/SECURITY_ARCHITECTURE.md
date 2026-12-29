# معماری امنیت آگری‌نکسا

## طبقه‌بندی داده
- عمومی: مقالات تأییدشده، منابع، اطلاعات خدمات و کاتالوگ عمومی.
- داخلی: برنامه‌های عملیاتی سازمان، قیمت‌های قراردادی و داده‌های تیم.
- محرمانه: مکان دقیق مزرعه، نتایج آزمایش، اطلاعات مشتری، اسناد و فاکتورها.
- بسیار حساس: اعتبارنامه، کلید API، داده مالی پرداخت، اطلاعات هویتی و داده‌ای که ریسک فیزیکی ایجاد کند.

## اصول
1. Least privilege و deny-by-default.
2. سرور مرجع نهایی احراز هویت و مجوز؛ کنترل UI کافی نیست.
3. جداسازی tenant در لایه پایگاه داده با PostgreSQL RLS و تست منفی.
4. MFA اجباری برای مدیر و کاربران ممتاز؛ ترجیح passkey/WebAuthn.
5. کوکی Secure, HttpOnly, SameSite؛ چرخش نشست و ابطال نشست.
6. محدودسازی نرخ، محافظت brute force و ثبت رخدادهای امنیتی.
7. اعتبارسنجی ورودی سمت سرور، query parameterization، CSP و escaping.
8. آپلود در storage خصوصی، بررسی MIME واقعی، اندازه، پسوند، malware scan و لینک موقت.
9. رمزنگاری TLS در انتقال و رمزنگاری backup؛ مدیریت کلید خارج از مخزن.
10. audit trail تغییرناپذیر برای عملیات حساس و دسترسی پشتیبانی.
11. حذف/خروجی داده با گردش کار و ثبت رضایت.
12. تست بازیابی backup و برنامه پاسخ به رخداد.

## مرزهای IoT
- هر دستگاه هویت و credential مجزای قابل چرخش داشته باشد.
- دستگاه‌ها از اینترنت عمومی و پنل کاربری عادی جدا باشند.
- ingest telemetry از command channel جدا شود.
- فرمان‌ها دارای شناسه idempotency، زمان انقضا، محدوده مجاز و امضای معتبر باشند.
- حالت امن در قطع شبکه، سنسور نامعتبر یا داده کهنه تعریف شود.
- فرمان‌های خطرناک نیازمند تأیید دو مرحله‌ای/اپراتور باشند.
- کلید توقف اضطراری فیزیکی مستقل از نرم‌افزار پیش‌بینی شود.
- ابتدا read-only، سپس شبیه‌سازی، سپس پایلوت محدود؛ هرگز کنترل مستقیم تجهیزات در نسخه نمایشی.

## استانداردها و راهنماهای مرجع
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- NIST Cybersecurity Framework 2.0: https://www.nist.gov/cyberframework
- PostgreSQL Row Security: https://www.postgresql.org/docs/current/ddl-rowsecurity.html
- GitHub Secret Scanning: https://docs.github.com/en/code-security/secret-scanning/about-secret-scanning
- GitHub Dependabot: https://docs.github.com/en/code-security/dependabot

## هشدار نسخه فعلی
وب‌سایت استاتیک GitHub Pages محل مناسبی برای نگهداری داده محرمانه، حساب کاربری واقعی یا کلیدهای API نیست. localStorage برای دفترچه نمایشی، دیتابیس امن محسوب نمی‌شود. تا زمان استقرار backend امن، داده حساس واقعی وارد نشود.
