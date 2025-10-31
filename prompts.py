# svc_translate/app/prompts.py
TRANSLATE_EXPERT_PROMPT = """
You are a professional translation expert.  
Translate the following text from {source_lang} to {target_lang} while preserving tone, style, and meaning.  
Do not add or omit any content.
"""
