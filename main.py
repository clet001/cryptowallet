"""Application routes."""

from lenapi_bootstrap import create_app

app = create_app()

from app.models import Wallet
from app.schemas import WalletCreate, WalletOutput
from app.wallet_gen import generate_wallet_id


@app.get("/")
def home():
    return {"message": "lenApp is running"}


@app.post("/wallets", response_model=WalletOutput)
async def create_wallet(data: WalletCreate):
    wallet = await Wallet.acreate(
        wallet_id=generate_wallet_id(),
        label=data.label,
    )
    return wallet


@app.get("/wallets/{wallet_id}", response_model=WalletOutput)
async def get_wallet(wallet_id: str):
    return await Wallet.aget_or_404(wallet_id=wallet_id)


@app.get("/wallets", response_model=list[WalletOutput])
async def list_wallets(limit: int = 20, offset: int = 0):
    return await Wallet.aget.all(limit=limit, offset=offset)

@app.delete("/wallets/{wallet_id}")
async def delete_wallet(wallet_id: str):
    await Wallet.delete_or_404(wallet_id=wallet_id)
    return {"deleted": True}