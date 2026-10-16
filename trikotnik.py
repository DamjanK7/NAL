def izrisi_trikotnik(visina):
    for i in range(1, visina + 1):
        presledki = " " * (visina - i)
        zvezdice = "*" * (2 * i - 1)
        print(presledki + zvezdice)


if __name__ == "__main__":
    try:
        n = int(input("Vnesi višino trikotnika: "))
        if n > 0:
            izrisi_trikotnik(n)
        else:
            print("Višina mora biti večja od 0.")
    except ValueError:
        print("Prosim, vnesi celo število.")
