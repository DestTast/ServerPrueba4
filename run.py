# run.py - Ejecutar servidor
# LOCAL: python run.py
# RENDER: automáticamente usa el Procfile

import uvicorn
import os

if __name__ == "__main__":
    # Detectar si estamos en Render o local
    is_render = os.environ.get("RENDER", False)

    if is_render:
        # Configuración para Render
        host = "0.0.0.0"
        port = int(os.environ.get("PORT", 10000))
        reload = False
        print(f"🚀 Servidor en RENDER: {host}:{port}")
    else:
        # Configuración local
        host = "127.0.0.1"
        port = 8000
        reload = True
        print("=" * 50)
        print("🖥️  Servidor LOCAL")
        print(f"   URL:  http://{host}:{port}")
        print(f"   Docs: http://{host}:{port}/docs")
        print("=" * 50)

    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=reload
    )
