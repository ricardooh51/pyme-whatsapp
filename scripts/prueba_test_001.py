import json
import os
import urllib.request

URL_EXEC = os.environ.get("CALZADO_EXEC_URL", "").strip()
if not URL_EXEC:
    raise ValueError("Falta CALZADO_EXEC_URL en PowerShell")

payload = {
    "sku_unico": "0001_NOVA_TR_ADIDAS_PLT-NG_270",
    "cantidad": 1,
    "modalidad": "ENVIO",
}

datos = json.dumps(payload).encode("utf-8")
req = urllib.request.Request(
    URL_EXEC,
    data=datos,
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urllib.request.urlopen(req, timeout=30) as resp:
    print("Estatus:", resp.status)
    print("Respuesta:", resp.read().decode("utf-8"))