#!/usr/bin/env python3
"""Busca el mail personal de un candidato con la API de SalesQL. Solo usa la librería estándar.

La clave va guardada como Network secret del entorno de Claude, que la agrega sola a cada pedido.
Fuera de Claude se lee de la variable de entorno SALESQL_API_KEY. Nunca la escribas en un archivo ni en un chat.
Cada persona encontrada consume 1 crédito. Ver los créditos que quedan no consume.
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://api-public.salesql.com/v1/"


class SalesQLError(Exception):
    pass


def get(path, params=None):
    key = os.environ.get("SALESQL_API_KEY")
    headers = {"Accept": "application/json", "User-Agent": "propel-recruiting-workflow/1.0"}
    if key:
        headers["Authorization"] = "Bearer " + key
    url = BASE + path + ("?" + urllib.parse.urlencode(params) if params else "")
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        if error.code in (401, 403):
            raise SalesQLError(f"{path}: HTTP {error.code}. Revisá el Network secret de api-public.salesql.com y tu plan.")
        raise SalesQLError(f"{path}: HTTP {error.code} {error.read().decode(errors='replace')[:300]}")


def personal_emails(data):
    """Solo mails personales (Direct) y verificados (Valid). Nunca los laborales."""
    person = (data or {}).get("person") or data or {}
    return [e["email"] for e in person.get("emails") or []
            if e.get("type") == "Direct" and e.get("status") == "Valid" and e.get("email")]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("credits", help="ver los créditos que quedan")
    find = commands.add_parser("find", help="buscar el mail personal de una persona")
    find.add_argument("--linkedin")
    find.add_argument("--name")
    find.add_argument("--company")
    args = parser.parse_args(argv)
    try:
        if args.command == "credits":
            print(json.dumps(get("allowance"), ensure_ascii=False, indent=2))
            return 0
        if args.linkedin:
            params = {"linkedin_url": args.linkedin}
        elif args.name and args.company:
            params = {"full_name": args.name, "organization_name": args.company}
        else:
            raise SalesQLError("Indicá --linkedin, o --name y --company.")
        emails = personal_emails(get("persons/enrich", {**params, "match_if_direct_email": "true"}))
        print(json.dumps({"found": bool(emails), "emails": emails}, ensure_ascii=False))
        return 0
    except (SalesQLError, OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
