import asyncio
from fastapi import FastAPI, Query, HTTPException
from fastapi.responses import PlainTextResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware

# Import the existing tool functions from the MCP server module
from games_server import flip_coin, roll_dice, roll_custom


app = FastAPI(
    title="Games MCP HTTP API", 
    version="1.0.0",
    description="A simple API for coin flipping and dice rolling games",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_class=PlainTextResponse)
async def health() -> str:
    return "ok"


@app.get("/flip-coin", response_class=PlainTextResponse)
async def http_flip_coin(flips: int = Query(1, ge=1, le=100)) -> str:
    return await flip_coin(str(flips))


@app.get("/roll-dice", response_class=PlainTextResponse)
async def http_roll_dice(
    dice: int = Query(1, ge=1, le=100),
    sides: int = Query(6, ge=2, le=1000),
) -> str:
    return await roll_dice(str(dice), str(sides))


@app.get("/roll-custom", response_class=PlainTextResponse)
async def http_roll_custom(expression: str = Query(..., description="e.g. 2d6+5")) -> str:
    return await roll_custom(expression)


# JSON API endpoints for better integration
@app.get("/api/flip-coin")
async def api_flip_coin(flips: int = Query(1, ge=1, le=100)):
    """Flip coins and return JSON response"""
    try:
        result = await flip_coin(str(flips))
        return JSONResponse(content={
            "success": True,
            "result": result,
            "flips": flips
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/roll-dice")
async def api_roll_dice(
    dice: int = Query(1, ge=1, le=100),
    sides: int = Query(6, ge=2, le=1000),
):
    """Roll dice and return JSON response"""
    try:
        result = await roll_dice(str(dice), str(sides))
        return JSONResponse(content={
            "success": True,
            "result": result,
            "dice": dice,
            "sides": sides
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/roll-custom")
async def api_roll_custom(expression: str = Query(..., description="e.g. 2d6+5")):
    """Roll custom dice expression and return JSON response"""
    try:
        result = await roll_custom(expression)
        return JSONResponse(content={
            "success": True,
            "result": result,
            "expression": expression
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


