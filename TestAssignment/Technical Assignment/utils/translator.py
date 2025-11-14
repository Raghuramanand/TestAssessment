from deep_translator import GoogleTranslator

def google_translate_api(input_lang, output_lang, content):
    translator = GoogleTranslator(source=input_lang, target=output_lang)
    return translator.translate(content)