# MedExpert v3
Streamlit Community Cloud: GitHub repository-yə bu qovluğun məzmununu yükləyin, əsas fayl interface.py. Lokal: pip install -r requirements.txt; streamlit run interface.py.
15 ilkin qayda saxlanılıb. İntensivlik 1–3, uyğun simptomların orta qiyməti ayrıca göstərilir; qayda uyğunluğu dəyişmir. Eyni uyğunluqda nümayiş nəticələri intensivliyə görə sıralanır. Müddət və gedişat yalnız xülasə üçündür. Tibbi diaqnoz və xəstəlik ağırlığı hesablanmır. Üçüncü modul üçün run_interface(analyze) əvvəlki list[str] müqaviləsini saxlayır; intensivlik inteqrasiyası ayrıca razılaşdırılmalıdır.
Test: python -m unittest discover -s tests

V4: Əlavə simptomlar, hər simptom üçün ayrıca müddət. Əlavə qaydalar tədris üçündür, klinik təsdiqi yoxdur. Müddət nəticə balına təsir etmir.
