#1
def normalize_name(raw: str):
    if raw == "":
        return ""
    words = raw.strip().split()
    return " ".join(words).title()
#2
def mask_phone(phone: str):
    phone = phone.strip()

    if phone == "":
        return ""
    if len (phone) <= 8:
        return phone
    return f"{phone[:5]}*****{phone[-3:]}"
#3
def slugify(title: str):
    if title == "":
        return ""
    
    words = title.strip().lower().split()
    return "-".join(words)
#4
def money(amount: float):
    text = f"{amount:,.2f}"
    text = text.replace(",", " ")
    return f"{text} som"
#cheking functions
print("normalize_name")
print(normalize_name("  aLi  vALIyev "))
print(normalize_name("sARvarBEK"))
print(normalize_name(""))

print("\nmask_phone")
print(mask_phone("+998901234567"))
print(mask_phone("12345"))
print(mask_phone(""))

print("\nslugify")
print(slugify("Sotuv hisoboti 2026"))
print(slugify("   Python    Darslari "))
print(slugify(""))

print("\nmoney")
print(money(1234567.5))
print(money(50000))
print(money(0))
