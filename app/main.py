from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database.db import prisma
from fastapi.middleware.cors import CORSMiddleware
from app.auth.routers.auth_router import router as auth_router
from app.user.routers.user_router import customer_router,vendor_router
from app.admin.routers.admin_settings_router import router as admin_settings_router
from app.vendor.routers.vendor_store_router import router as vendor_store_router
from app.vendor.routers.vendor_kyc_router import router as vendor_kyc_router
from app.vendor.routers.connect_router import router as stripe_connect_router
from app.advertisement.routers import router as advertisement_router
from app.category.routers import router as category_router
from app.product.routers import router as product_router
from app.product.search_routers import router as search_router
from app.store.routers import router as store_router
from app.cart.routers import router as cart_router
from app.static_page.routers import router as static_page_router
from app.faq.routers import router as faq_router
from app.marketing_product.routers import router as marketing_product_router
from app.admin.routers.admin_marketing_setting_router import router as admin_marketing_setting_router
from app.order.routers import router as order_router
from app.chat.routers import router as chat_router
from app.live.routers import router as live_stream_router
from app.admin.routers.admin_dashboard_router import router as admin_dashboard_router
from app.admin.routers.admin_system_setting_router import router as admin_system_setting_router
from app.user.routers.wallet_router import router as wallet_router
from app.report.routers import router as report_router
from app.upload.routers import router as upload_router


@asynccontextmanager
async def lifespan(_: FastAPI):
    await prisma.connect()
    try:
        await prisma.execute_raw('ALTER TABLE "Order" ADD COLUMN IF NOT EXISTS "paymentMethod" TEXT NOT NULL DEFAULT \'ONLINE\';')
    except Exception as e:
        import logging
        logging.getLogger("uvicorn").warning(f"DB auto-migration error: {e}")
    yield
    await prisma.disconnect()


app = FastAPI(
    title="NexPrime API",
    description="E-commerce API with FastAPI and Prisma",
    version="1.0.0",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"], 
    allow_headers=["*"], 
)



@app.get("/")
async def root():
    return {
        "message": "Welcome to NexPrime API",
        "status": "Running",
        "database": "Connected"
    }


app.include_router(auth_router)
app.include_router(customer_router)
app.include_router(vendor_router)
app.include_router(admin_settings_router)
app.include_router(advertisement_router)
app.include_router(category_router)
app.include_router(search_router)
app.include_router(product_router)
app.include_router(vendor_store_router)
app.include_router(vendor_kyc_router)
app.include_router(stripe_connect_router)
app.include_router(store_router)
app.include_router(cart_router)
app.include_router(static_page_router)
app.include_router(faq_router)
app.include_router(marketing_product_router)
app.include_router(admin_marketing_setting_router)
app.include_router(order_router)
app.include_router(chat_router)
app.include_router(live_stream_router)
app.include_router(admin_dashboard_router)
app.include_router(admin_system_setting_router)
app.include_router(wallet_router)
app.include_router(report_router)
app.include_router(upload_router)
