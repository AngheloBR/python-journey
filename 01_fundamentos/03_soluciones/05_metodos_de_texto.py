# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 01: Fundamentos
#  Soluciones 05: Trabajar con texto
# ══════════════════════════════════════════════════════════════
#
#  ⚠️  Intenta resolver los ejercicios por tu cuenta primero.
#  Solo revisa esto si ya lo intentaste y no pudiste.
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
curso = "Programación"
print(curso[0])     # P
print(curso[-1])    # n
print(curso[:3])    # Pro


# ─────────────────────────────────────────
#  Ejercicio 2
# ─────────────────────────────────────────
entrada = "   MATEMÁTICA  "
limpia = entrada.strip().lower()
print(limpia)                   # matemática
print(limpia == "matemática")   # True


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
frase = "python es divertido"
print(len(frase.split()))   # 3
print(frase[::-1])          # oditrevid se nohtyp


# ─────────────────────────────────────────
#  Ejercicio 4
# ─────────────────────────────────────────
correo = input("Correo: ").strip()
print("@" in correo and correo.endswith(".com"))
# "  ana@mail.com " → True
# "ana.mail.com"    → False
