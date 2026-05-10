import asyncio
from googletrans import Translator, LANGUAGES

translator = Translator()

async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        result = await asyncio.to_thread(translator.translate, text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Error: {e}"

async def LangDetect(text: str, set_param: str = "all") -> str:
    try:
        result = await asyncio.to_thread(translator.detect, text)
        lang = result.lang
        confidence = getattr(result, 'confidence', 'N/A')
        
        if set_param == "lang": return lang
        elif set_param == "confidence": return str(confidence)
        else: return f"Language: {lang}, Confidence: {confidence}"
    except Exception as e:
        return f"Error: {e}"

async def CodeLang(lang: str) -> str:
    lang_lower = lang.lower()
    if lang_lower in LANGUAGES: return LANGUAGES[lang_lower].capitalize()
    for code, name in LANGUAGES.items():
        if name.lower() == lang_lower: return code
    return "Error: Language not found"

async def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        headers = f"{'N':<4} | {'Language':<15} | {'ISO-639 code':<15} | {'Text':<30}"
        separator = "-" * 70
        output_lines = [headers, separator]
        
        for i, (code, name) in enumerate(LANGUAGES.items(), 1):
            translated_text = ""
            if text:
                try:
                    res = await asyncio.to_thread(translator.translate, text, dest=code)
                    translated_text = res.text
                except:
                    translated_text = "Error"
            output_lines.append(f"{i:<4} | {name.capitalize():<15} | {code:<15} | {translated_text:<30}")
            
        final_output = "\n".join(output_lines)
        
        if out == "screen":
            print(final_output)
        elif out == "file":
            with open("lang_list_gtrans4.txt", "w", encoding="utf-8") as f:
                f.write(final_output)
        return "Ok"
    except Exception as e:
        return f"Error: {e}"