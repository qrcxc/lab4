from deep_translator import GoogleTranslator
from langdetect import detect, detect_langs

def CodeLang(lang: str) -> str:
    langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
    lang_lower = lang.lower()
    
    if lang_lower in langs_dict.values():
        for name, code in langs_dict.items():
            if code == lang_lower: return name.capitalize()
            
    if lang_lower in langs_dict:
        return langs_dict[lang_lower]
        
    return "Error: Language not found"

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        return GoogleTranslator(source=scr, target=dest).translate(text)
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set_param: str = "all") -> str:
    try:
        lang = detect(text)
        langs = detect_langs(text)
        confidence = langs[0].prob if langs else 'N/A'
        
        if set_param == "lang": return lang
        elif set_param == "confidence": return str(confidence)
        else: return f"Language: {lang}, Confidence: {confidence}"
    except Exception as e:
        return f"Error: {e}"

def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
        output_lines = [f"{'N':<4} | {'Language':<15} | {'ISO Code':<15} | {'Text' if text else ''}", "-" * 60]
        
        for i, (name, code) in enumerate(langs_dict.items(), 1):
            trans_text = TransLate(text, 'auto', code) if text else ""
            output_lines.append(f"{i:<4} | {name.capitalize():<15} | {code:<15} | {trans_text}")
            
        res = "\n".join(output_lines)
        if out == "screen": print(res)
        elif out == "file":
            with open("lang_list_deeptr.txt", "w", encoding="utf-8") as f: f.write(res)
        return "Ok"
    except Exception as e:
        return f"Error: {e}"