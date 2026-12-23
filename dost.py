"""Küçük dostların yüzleri, kulakları, kanatları ve kuyrukları."""
TURLER = ["Yok", "Kedi", "Köpek", "Kuş", "Tavşan", "Tilki", "Panda"]


def dost(tur, renk, dalga=0, uyku=False):
    if tur=="Yok":
        return ""
    panda=tur=="Panda"
    kus=tur=="Kuş"
    ana="#fff5ed" if panda else renk
    kulak="#302843" if panda else ana
    # Bir tarafı çizip diğer tarafa yansıt.
    kenar={
        "Kedi":'<path d="M10 -28Q38 -65 41 -49L44 -4Z"/><path fill="#ffabc3" stroke="none" d="M22 -27L36 -44L39 -17Z"/>',
        "Köpek":'<path d="M26 -29Q59 -43 62 9Q48 34 34 1Z"/><path d="M41 -17Q55 -13 51 8" fill="none" stroke="#372741" opacity=".3"/>',
        "Kuş":'<path d="M21 17Q53 15 43 44Q23 48 21 17Z"/>',
        "Tavşan":'<ellipse cx="23" cy="-50" rx="14" ry="36"/><ellipse cx="23" cy="-50" rx="7" ry="26" fill="#ffabb9" stroke="none"/>',
        "Tilki":'<path d="M8 -25L40 -62L44 -6Z"/><path fill="#392641" d="M27 -46L40 -62L42 -39Z"/>',
        "Panda":'<circle cx="34" cy="-26" r="17"/>'
    }[tur]
    degisim=0 if uyku else dalga
    parca=f"""<g transform="translate(395 {390-abs(degisim)*11}) scale(.98)" stroke="#2c1c37" stroke-width="3.3" stroke-linejoin="round" stroke-linecap="round" fill="{ana}">
    <ellipse cy="58" rx="43" ry="6" fill="#271739" opacity=".18" stroke="none"/>"""
    if tur in ("Kedi","Köpek","Tilki"):
        parca+=f"""<g transform="rotate({12*degisim} 26 42)"><path d="M18 38Q43 42 46 20Q68 -3 66 28Q62 57 21 51Z"/>
        <path d="M46 20Q68 -3 66 28L59 23L55 31Z" fill="#fff6df" stroke="none"/></g>"""
    parca+='<ellipse cy="31" rx="32" ry="28"/><ellipse cy="35" rx="21" ry="20" fill="#fff2df" stroke="none"/>'
    for yon in (-1,1):
        parca+=f"""<g transform="scale({yon} 1)"><ellipse cx="19" cy="52" rx="12" ry="7" fill="{'#ffc450' if kus else kulak}"/>
        <g fill="{kulak}" transform="rotate({degisim*(24 if kus else 6)} 28 {21 if kus else -22})">{kenar}</g></g>"""
    parca+=f"""<g transform="rotate({degisim*5})"><path d="M-44 0Q-44 -37 0 -37Q44 -37 44 0C53 43 -53 43 -44 0Z"/>
    <path fill="#fff" opacity=".27" stroke="none" d="M-37 -12Q-19 -45 23 -26Q-12 -30 -37 -12Z"/>"""
    if tur=="Kuş":
        parca+='<path d="M-6 -33Q-26 -63 1 -44Q25 -61 10 -34" />'
    if tur=="Kedi":
        parca+='<path d="M-16 -31L-12 -20M0 -33V-21M16 -31L12 -20" opacity=".4" stroke-width="5"/>'
    if tur=="Tilki":
        parca+='<path d="M-43 0Q-15 3 0 18Q15 3 43 0Q46 31 0 31Q-46 31 -43 0" fill="#fff4df" stroke="none"/>'
    for yon in (-1,1):
        parca+=f'<g transform="scale({yon} 1)">'
        if panda or (tur=="Köpek" and yon==1):
            parca+='<ellipse cx="19" cy="-3" rx="15" ry="18" fill="#44314b" stroke="none"/>'
        if uyku:
            parca+='<path d="M9 0Q18 9 27 0" fill="none"/>'
        else:
            parca+='<ellipse cx="18" cy="-1" rx="8" ry="11" fill="#241932"/><circle cx="15" cy="-5" r="4" fill="white" stroke="none"/><circle cx="21" cy="4" r="2" fill="#ffce85" stroke="none"/>'
        parca+='<ellipse cx="29" cy="11" rx="8" ry="4" fill="#ff879d" stroke="none"/>'
        if tur=="Kedi":
            parca+='<path d="M36 7L51 3M36 13L50 16" fill="none" stroke-width="2"/>'
        parca+='</g>'
    if kus:
        parca+='<path d="M-10 8Q0 -2 10 8L0 17Z" fill="#ffc04f"/>'
    else:
        parca+='<path d="M-5 7Q0 3 5 7L0 11Z" fill="#512537"/><path d="M-9 13Q-5 18 0 12Q5 18 9 13" fill="none" stroke-width="2.5"/>'
    return parca+'</g><path d="M-17 32L0 38L17 32L14 46L0 40L-14 46Z" fill="#ff6899"/><circle cy="39" r="5" fill="#ffda6c"/></g>'
