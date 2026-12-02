"""
interface.py — Modul 2: İstifadəçi interfeysi və məlumatların daxil edilməsi
Müəllif: Fidan

Vəzifələr:
  1. Simptomların seçilməsi üçün checkbox interfeysi (Streamlit);
  2. Simptom axtarışı və siyahıda olmayan simptomun əl ilə yazılması;
  3. Boş, təkrar və yanlış daxil edilmiş məlumatların yoxlanması;
  4. Təsdiqlənmiş simptomların əsas sistemə (inference_engine) ötürülməsi.

Tədris nümunəsidir; tibbi diaqnoz üçün deyil.

İşə salmaq:   streamlit run interface.py      (müstəqil test)
              streamlit run main.py           (bütün modullarla birlikdə)
"""
from difflib import get_close_matches

from knowledge_base import all_symptoms

DISCLAIMER = ("⚠️ Bu proqram yalnız tədris məqsədli prototipdir və "
              "həkim diaqnozunu əvəz etmir. Sağlamlıq problemi üçün həkimə müraciət edin.")


# ---------------------------------------------------------------------------
# 1. Məlumatın təmizlənməsi və yoxlanması (Streamlit-dən asılı deyil, test edilə bilər)
# ---------------------------------------------------------------------------
def normalize(text):
    """Mətni müqayisə üçün standart formaya salır (boşluqlar, böyük/kiçik hərf).
    Azərbaycan dilində 'İ' və 'I' hərflərinin düzgün kiçildilməsi nəzərə alınır."""
    text = str(text).replace("İ", "i").replace("I", "ı")
    return " ".join(text.lower().split())


def parse_free_text(text):
    """'baş ağrısı, qızdırma; öskürək' kimi mətni simptomlar siyahısına çevirir."""
    for sep in (";", "\n"):
        text = text.replace(sep, ",")
    items = [normalize(part) for part in text.split(",")]
    return [item for item in items if item]


def validate_symptoms(selected, free_text="", known=None):
    """
    Daxil edilmiş simptomları yoxlayır.

    Qaytarır: (valid, errors, warnings)
      valid    — təkrarsız və bilik bazasında mövcud olan simptomlar (sıralı siyahı)
      errors   — işi dayandıran xətalar (valid boşdursa və ya naməlum simptom varsa)
      warnings — xəbərdarlıqlar (məsələn, yalnız 1 simptom seçilibsə)
    """
    known = list(all_symptoms if known is None else known)
    known_set = set(known)
    errors, warnings = [], []

    valid = {normalize(s) for s in selected}
    unknown = []
    for item in parse_free_text(free_text):
        if item in known_set:
            valid.add(item)
        else:
            unknown.append(item)

    valid = {s for s in valid if s in known_set}

    for item in unknown:
        hint = get_close_matches(item, known, n=2, cutoff=0.6)
        msg = f"'{item}' simptomu bilik bazasında yoxdur."
        if hint:
            msg += " Nəzərdə tutduğunuz: " + ", ".join(f"'{h}'" for h in hint) + "?"
        errors.append(msg)

    if not valid and not unknown:
        errors.append("Heç bir simptom seçilməyib. Ən azı bir simptom seçin.")
    elif len(valid) == 1 and not errors:
        warnings.append("Yalnız 1 simptom seçilib; nəticənin dəqiqliyi aşağı ola bilər.")

    return sorted(valid), errors, warnings


# ---------------------------------------------------------------------------
# 2. İstifadəçi interfeysi
LEVELS = ['Yüngül', 'Orta', 'Güclü']

def demo_analyze(symptoms, severity=None):
    from knowledge_base import knowledge_base
    severity = severity or {}
    selected = set(symptoms)
    results = []
    for disease, rule in knowledge_base.items():
        matched = selected & rule
        if not matched: continue
        score = len(matched)/len(rule)
        intensity = sum(severity.get(s, 1) for s in matched)/len(matched)
        results.append(dict(disease=disease, score=score, matched=sorted(matched), intensity=intensity))
    return sorted(results, key=lambda r: (-r['score'], -r['intensity'], r['disease']))

def run_interface(analyze=None):
    import streamlit as st
    st.set_page_config(page_title='MedExpert | Simptom yoxlaması', page_icon='✚', layout='wide')
    st.markdown('''<style>
    .stApp {background:#f0f6f8;color:#183849}
    .block-container {max-width:1050px;padding-top:2rem}
    .hero {background:linear-gradient(120deg,#123c53,#087f83);padding:32px;border-radius:24px;color:white;margin-bottom:20px}
    .hero h1 {color:white;font-size:38px;margin:0}.hero p {color:#d9f5f4;margin:8px 0}
    [data-testid="stVerticalBlockBorderWrapper"] {background:white;border-radius:18px}
    .stButton button[kind="primary"] {background:#087f83;color:white;border:0;border-radius:12px;min-height:46px}
    </style><div class="hero"><p>✚ &nbsp; MEDEXPERT</p><h1>Bu gün özünüzü necə hiss edirsiniz?</h1><p>Əlamətlərinizi qeyd edin və tədris məqsədli simptom qiymətləndirməsinə baxın.</p></div>''', unsafe_allow_html=True)
    st.caption(DISCLAIMER)
    state=st.session_state
    def reset():
        for k in list(state):
            if k.startswith('med_'): del state[k]
    st.button('Yeni müraciət / sıfırla',on_click=reset)
    left,right=st.columns([3,2])
    with left:
        with st.container(border=True):
            st.subheader('01 · Əlamətləriniz')
            picked=st.multiselect('Hansı simptomları hiss edirsiniz?',all_symptoms,key='med_picked',placeholder='Simptom yazın və ya siyahıdan seçin')
            free=st.text_input('Əlavə simptomlar',key='med_free',placeholder='Məsələn: baş ağrısı, halsızlıq')
            valid,errors,warnings=validate_symptoms(picked,free)
        with st.container(border=True):
            st.subheader('02 · Simptomların intensivliyi')
            st.caption('Hər əlamətin sizi nə qədər narahat etdiyini seçin.')
            severity={}
            durations={}
            if not valid: st.info('Əvvəlcə simptom seçin.')
            for s in valid:
                level=st.radio(s,LEVELS,horizontal=True,key='med_level_'+s)
                severity[s]=LEVELS.index(level)+1
                durations[s]=st.selectbox('Davametmə müddəti — '+s,['Bu gün','1–3 gün','4–7 gün','1 həftədən çox'],key='med_days_'+s)
    with right:
        with st.container(border=True):
            st.subheader('03 · Əlavə məlumat')
            duration=st.selectbox('Nə vaxtdan davam edir?',['Bu gün','1–3 gün','4–7 gün','1 həftədən çox'],key='med_duration')
            trend=st.radio('Vəziyyətiniz necə dəyişib?',['Dəyişməyib','Yaxşılaşıb','Pisləşib'],key='med_trend')
            st.caption('Müddət və dəyişmə müraciət xülasəsində göstərilir; tibbi risk hesablanmır.')
        with st.container(border=True):
            st.subheader('Müraciət xülasəsi')
            for s in valid: st.write(f'{s} — {LEVELS[severity[s]-1]} · {durations[s]}')
            if not valid: st.caption('Hələ simptom seçilməyib.')
            submit=st.button('Nəticəni göstər',type='primary',use_container_width=True)
    signature=(tuple(valid),tuple(sorted(severity.items())),tuple(sorted(durations.items())),duration,trend)
    if 'nəfəs darlığı' in valid:
        st.warning('Nəfəs darlığı qəfil və ya güclüdürsə, təcili tibbi yardım alın. Nəticəni gözləməyin.')
    if submit:
        state.pop('med_result',None)
        for e in errors: st.error(e)
        for w in warnings: st.warning(w)
        if not errors:
            state.med_result=(signature,(analyze(valid) if analyze else demo_analyze(valid,severity)))
    if not errors and 'med_result' in state and state.med_result[0]==signature:
        st.divider(); st.subheader('04 · Qiymətləndirmə nəticəsi')
        st.caption('Qayda uyğunluğu tibbi ehtimal deyil. İntensivlik yalnız sizin bildirdiyiniz əlamətlərə aiddir, xəstəliyin ağırlıq dərəcəsinə yox.')
        st.write(f'Müddət: {duration} · Gedişat: {trend}')
        results=state.med_result[1]
        if not results: st.info('Uyğun qayda tapılmadı.')
        elif isinstance(results,list) and all(isinstance(r,dict) for r in results):
            for r in results:
                matched=r.get('matched',[]); score=max(0.,min(1.,float(r.get('score',0))))
                intensity=sum(severity[s] for s in matched if s in severity)/max(1,sum(s in severity for s in matched))
                with st.container(border=True):
                    st.markdown('### '+r.get('disease','Naməlum'))
                    st.write(f'Qayda uyğunluğu: {score:.0%}'); st.progress(score)
                    if intensity:
                        label='Yüngül' if intensity<1.5 else 'Orta' if intensity<2.5 else 'Güclü'
                        st.write(f'Uyğun əlamətlərin orta intensivliyi: **{label}** ({intensity:.1f}/3)'); st.progress(intensity/3)
                    st.caption('Uyğun əlamətlər: '+', '.join(matched))
        else: st.write(results)
        st.info('Diaqnoz və müalicə üçün həkimə müraciət edin.')

if __name__ == "__main__":
    from inference_engine import analyze_symptoms
    run_interface(analyze=analyze_symptoms)
