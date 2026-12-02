"""
main.py — Bütün modulların birləşdirilməsi.
Nurçinin inference_engine modulu Fidanın interface modulu ilə birləşdirilir.
İşə salmaq: streamlit run main.py
"""

from inference_engine import analyze_symptoms
from interface import run_interface


if __name__ == "__main__":
    run_interface(analyze=analyze_symptoms)
