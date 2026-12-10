# vole.py
# Vole makinesi simülatörünün ana dosyası.
# Şimdilik sadece iskelet var, program okuma ve komut satırı sonraki günlerde eklenecek.

from memory import VoleBellek


def ana_program():
    ana_bellek = VoleBellek()
    print("Vole makinesi hazir. Bellek hucre sayisi:", len(ana_bellek.hucre_listesi))


if __name__ == "__main__":
    ana_program()
