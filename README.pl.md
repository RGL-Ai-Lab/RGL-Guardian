![RGL Guardian](docs/banner.svg)

# RGL Guardian
[English](README.md) · [Licencja MIT](LICENSE)

Korelacja aktualności heartbeatów, transportu i integralności. Nieaktualny raport nie oznacza awarii.

![Schemat działania](docs/flow.svg)

Python 3.9+, bez dodatkowych bibliotek.

    git clone https://github.com/RGL-Ai-Lab/RGL-Guardian.git
    cd RGL-Guardian
    python3 guardian.py examples/healthy.json --now 1000

Przykład syntetyczny, z ustalonym czasem dla powtarzalności. Dla rzeczywistych danych pomiń --now. Schemat danych w examples i testach.

## Ograniczenia

Dane wejściowe dostarcza użytkownik; narzędzie nie uwierzytelnia źródła, nie łączy się z hostami i nie naprawia usług. Dwa pomiary nie są dowodem fizycznej awarii.

    python3 -m unittest -v

Wersja 0.1.0 — samodzielny moduł, nie prywatna infrastruktura RGL.
