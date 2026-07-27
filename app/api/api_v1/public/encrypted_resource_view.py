import pinject
from fastapi import APIRouter, Depends
from fastapi import Request as FastRequest

from app.controllers.v1 import EncryptedResourceController
from app.schema.v1 import EncryptedResourceSchema
from app.security import DecryptRequest, EncryptResponse, KeyManager

encrypted_resource_router = APIRouter()
encrypted_resource_base_url = "/encrypted/api/v1"

obj_graph = pinject.new_object_graph(
    modules=None,
    classes=[EncryptedResourceController, KeyManager],
)

resource_controller: EncryptedResourceController = obj_graph.provide(
    EncryptedResourceController
)


@encrypted_resource_router.get("/encryption-key", status_code=200)
def get_encryption_key():
    return resource_controller.encryption_key()


@encrypted_resource_router.post(
    "/encrypted-request", dependencies=[Depends(DecryptRequest(KeyManager()))]
)
def process_encrypted_request(
    data: EncryptedResourceSchema, request: FastRequest
):  # noqa
    return resource_controller.process_encrypted_request(data=request.state.payload)


@encrypted_resource_router.get("/encrypted-response")
def encrypted_response():  # noqa
    return EncryptResponse(content=resource_controller.encrypted_response())
