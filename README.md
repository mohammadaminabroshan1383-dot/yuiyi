# سامانه انتخاب واحد - نسخه بدون Router

## اجرا در ویندوز

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Swagger: http://127.0.0.1:8000/docs

همه endpointها عمداً داخل `main.py` قرار گرفته‌اند و از `APIRouter` استفاده نشده است.

