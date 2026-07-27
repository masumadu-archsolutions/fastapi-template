from fastapi import FastAPI

from .public import (
    async_resource_base_url,
    async_resource_router,
    encrypted_resource_base_url,
    encrypted_resource_router,
    sync_resource_base_url,
    sync_resource_router,
)


def init_api_v1(app: FastAPI):
    app.include_router(
        router=async_resource_router,
        tags=["AsyncResource"],
        prefix=async_resource_base_url,
    )
    app.include_router(
        router=sync_resource_router,
        tags=["SyncResource"],
        prefix=sync_resource_base_url,
    )
    app.include_router(
        router=encrypted_resource_router,
        tags=["EncryptedResource"],
        prefix=encrypted_resource_base_url,
    )
