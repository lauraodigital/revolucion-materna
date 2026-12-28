# Cuenta las registradas reales en la lista de Hostinger Reach y guarda solo el número.
# No imprimir contactos: los registros de GitHub de este proyecto son públicos.
import json, os, sys, urllib.request
PERFIL = "ceeaf72b-8820-47cf-b64d-533e3ac171fb"
ETIQUETA = "b4c74f7b-d84b-4666-8846-d3d38915c62a"  # la que pone el formulario de la lista

def pagina(n):
    url = (f"https://developers.hostinger.com/api/reach/v1/profiles/{PERFIL}/contacts"
           f"?tag_uuid={ETIQUETA}&per_page=100&page={n}")
    r = urllib.request.Request(url, headers={"Authorization": "Bearer " + os.environ["HOSTINGER_API_TOKEN"].strip(),
                                             "Accept": "application/json", "User-Agent": "contador-lista/1.0"})
    with urllib.request.urlopen(r, timeout=30) as resp:
        return json.load(resp)

def contar(pagina):
    total, n = 0, 1
    while True:
        d = pagina(n)
        # Los registros con "prueba" en el nombre no cuentan.
        total += sum("prueba" not in (c.get("name") or "").lower() for c in d["data"])
        if n * d["meta"]["per_page"] >= d["meta"]["total"]:
            return total
        n += 1

if __name__ == "__main__":
    try:
        total = contar(pagina)
    except Exception as e:
        sys.exit(f"No se pudo consultar la lista: {type(e).__name__} {getattr(e, 'code', '')}")
    with open("registradas.json", "w") as f:
        f.write(json.dumps({"total": total}) + "\n")
    print("Registradas:", total)
