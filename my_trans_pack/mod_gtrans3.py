import sys
from googletrans import Translator, LANGUAGES

# Перевірка версії Python (завдання 5)
if sys.version_info >= (3, 13):
    print("УВАГА! Програма запущена на Python 3.13 або вище. Модуль gtrans3 може працювати нестабільно.")

translator = Translator()

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        return translator.translate(text, src=scr, dest=dest).text
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set_param: str = "all") -> str:
    try:
        result = translator.detect(text)
        if set_param == "lang": return result.lang
        elif set_param == "confidence": return str(getattr(result, 'confidence', 'N/A'))
        else: return f"Language: {result.lang}, Confidence: {getattr(result, 'confidence', 'N/A')}"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    lang_lower = lang.lower()
    if lang_lower in LANGUAGES: return LANGUAGES[lang_lower].capitalize()
    for code, name in LANGUAGES.items():
        if name.lower() == lang_lower: return code
    return "Error: Language not found"

def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        output_lines = [f"{'N':<4} | {'Language':<15} | {'ISO Code':<15} | {'Text' if text else ''}", "-" * 60]
        for i, (code, name) in enumerate(LANGUAGES.items(), 1):
            trans_text = TransLate(text, 'auto', code) if text else ""
            output_lines.append(f"{i:<4} | {name.capitalize():<15} | {code:<15} | {trans_text}")
        
        res = "\n".join(output_lines)
        if out == "screen": print(res)
        elif out == "file":
            with open("lang_list_gtrans3.txt", "w", encoding="utf-8") as f: f.write(res)
        return "Ok"
    except Exception as e:
        return f"Error: {e}"