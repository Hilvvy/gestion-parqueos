"""Verifica una instalación en ejecución: el servidor responde y un usuario puede ingresar.

Uso (con el servidor iniciado):
    python scripts/smoke_install.py --email administracion.demo@ulacit.ed.cr --password ...

Solo usa la biblioteca estándar, por lo que funciona igual en Windows, macOS y Linux.
"""

import argparse
import http.cookiejar
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request


def wait_for(url, seconds):
    deadline = time.monotonic() + seconds
    while True:
        try:
            with urllib.request.urlopen(url, timeout=5) as response:
                return response.status
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            if time.monotonic() > deadline:
                raise SystemExit(f"FALLO: {url} no respondió en {seconds} s.")
            time.sleep(2)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default="http://127.0.0.1:8000")
    parser.add_argument("--email", required=True)
    parser.add_argument("--password", required=True)
    parser.add_argument("--timeout", type=int, default=90)
    args = parser.parse_args()
    base = args.base.rstrip("/")

    wait_for(f"{base}/login/", args.timeout)
    print("OK  la página de ingreso responde")

    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    with opener.open(f"{base}/login/", timeout=10) as response:
        page = response.read().decode("utf-8")
    token = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', page)
    if not token:
        raise SystemExit("FALLO: la página de ingreso no incluye el token CSRF.")
    data = urllib.parse.urlencode(
        {
            "csrfmiddlewaretoken": token.group(1),
            "username": args.email,
            "password": args.password,
        }
    ).encode()
    request = urllib.request.Request(
        f"{base}/login/", data=data, headers={"Referer": f"{base}/login/"}
    )
    with opener.open(request, timeout=10) as response:
        landed = urllib.parse.urlparse(response.geturl()).path
    if landed.startswith("/login"):
        raise SystemExit(f"FALLO: no se pudo ingresar con {args.email}.")
    print(f"OK  ingreso con {args.email}")

    with opener.open(f"{base}/", timeout=10) as response:
        if response.status != 200:
            raise SystemExit(f"FALLO: el panel principal respondió {response.status}.")
    with opener.open(f"{base}/static/parking/style.css", timeout=10) as response:
        if response.status != 200:
            raise SystemExit("FALLO: los archivos estáticos no se sirven.")
    print("OK  panel principal y archivos estáticos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
