
import getpass
import requests


def main():
    print("CORE Sync - GitHub Token Test")
    print("-" * 35)

    token = getpass.getpass("GitHub-Token eingeben: ").strip()

    if not token:
        print("FEHLER: Kein Token eingegeben.")
        return

    try:
        response = requests.get(
            "https://api.github.com/user",
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "CORE-Sync-Diagnostic",
            },
            timeout=20,
        )

        print(f"\nHTTP-Status: {response.status_code}")

        if response.status_code == 200:
            user = response.json()
            print("ERGEBNIS: Token funktioniert.")
            print("GitHub-Benutzer:", user.get("login"))

        elif response.status_code == 401:
            print("ERGEBNIS: GitHub lehnt den Token ab.")
            try:
                print("GitHub-Details:", response.json().get("message"))
            except ValueError:
                print(response.text[:500])

        else:
            print("ERGEBNIS: Andere GitHub-Antwort.")
            print(response.text[:1000])

    except requests.RequestException as exc:
        print("Netzwerkfehler:", exc)


if __name__ == "__main__":
    main()
