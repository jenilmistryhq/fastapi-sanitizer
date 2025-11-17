from fastapi import FastAPI
from fastapi_sanitizer import SanitizerMiddleware


# ====================================================
# FASTAPI APP USING CONFIGURABLE MIDDLEWARE
# ====================================================
app = FastAPI()

app.add_middleware(
    SanitizerMiddleware,
    allowed_tags=["b", "i", "u"],              # allow minimal HTML
    script_allowed_fields=["raw_js_input"],    # fields allowed to contain <script>
    whitelist_fields=["system_status"],        # never sanitize these fields
)


@app.post("/demo")
def demo(data: dict):
    return {
        "received": data,
        "message": "Sanitizer with middleware config works!"
    }