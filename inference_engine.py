"""
inference_engine.py — Modul 3: Məntiqi nəticəçıxarma mexanizmi
Müəllif: Nurçin

Vəzifələr:
  1. İstifadəçinin seçdiyi simptomları bilik bazasındakı qaydalarla müqayisə etmək;
  2. Uyğun xəstəlikləri və uyğun gələn simptomları müəyyənləşdirmək;
  3. Qayda uyğunluğu göstəricisini hesablamaq;
  4. Nəticələri uyğunluq göstəricisinə görə sıralamaq;
  5. Nəticənin hansı simptomlara əsaslandığını izah etmək.

Qeyd: Bu modul yalnız tədris məqsədli prototip üçündür. Tibbi diaqnoz qoymur.
"""

from knowledge_base import knowledge_base


def analyze_symptoms(selected_symptoms):
    """
    Simptomları bilik bazası ilə müqayisə edir.

    Giriş:
        selected_symptoms — istifadəçinin seçdiyi simptomların siyahısı.

    Çıxış:
        Hər uyğun xəstəlik üçün dictionary-lərdən ibarət siyahı:
        disease — xəstəliyin adı;
        score — qayda uyğunluğu (0.0–1.0);
        matched — uyğun gələn simptomlar;
        matched_count — uyğun gələn simptomların sayı;
        total_count — həmin xəstəliyin qaydasındakı simptomların sayı;
        explanation — nəticənin qısa izahı.

    Qayda uyğunluğu tibbi ehtimal və ya diaqnoz faizi deyil.
    """
    selected = {str(symptom).strip().casefold() for symptom in selected_symptoms}
    results = []

    for disease, rule_symptoms in knowledge_base.items():
        rule = {str(symptom).strip().casefold() for symptom in rule_symptoms}
        matched = sorted(selected.intersection(rule))

        # Heç bir simptom uyğun gəlmirsə, bu xəstəlik nəticəyə əlavə edilmir.
        if not matched:
            continue

        # Uyğunluq: uyğun gələn simptomların qaydadakı ümumi simptomlara nisbəti.
        score = len(matched) / len(rule) if rule else 0.0

        explanation = (
            f"{disease} üçün bilik bazasında göstərilən "
            f"{len(rule)} simptomdan {len(matched)}-i istifadəçinin "
            f"seçdiyi simptomlarla uyğun gəldi."
        )

        results.append({
            "disease": disease,
            "score": score,
            "matched": matched,
            "matched_count": len(matched),
            "total_count": len(rule),
            "explanation": explanation,
        })

    # Əvvəl uyğunluq göstəricisi, sonra uyğun simptomların sayı nəzərə alınır.
    results.sort(
        key=lambda item: (
            -item["score"],
            -item["matched_count"],
            item["disease"]
        )
    )
    return results


def explain_result(result):
    """Bir nəticə obyektinin istifadəçi üçün oxunaqlı izahını qaytarır."""
    if not result:
        return "Uyğun nəticə yoxdur."

    symptoms = ", ".join(result["matched"])
    return (
        f'{result["disease"]}: uyğun gələn simptomlar — {symptoms}. '
        f'Qayda uyğunluğu: {result["score"]:.0%}. '
        f'{result["explanation"]}'
    )


if __name__ == "__main__":
    # Modulun ayrıca yoxlanılması üçün nümunə.
    sample_symptoms = ["qızdırma", "öskürək", "halsızlıq"]
    for item in analyze_symptoms(sample_symptoms):
        print(explain_result(item))
