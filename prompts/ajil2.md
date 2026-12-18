# Ажил 2

AI: ChatGPT GPT-6.2
Огноо: 2026-12-18

## Prompt 1
validators.py-ийн хэрэгжүүлэлтийн кодод үндэслэн
pytest тест бич. Docstring-ийг ашиглахгүй.

## AI гаралт
tests_ai_code_only/test_code_only.py
Кодын одоогийн зан төлөвт үндэслэсэн 10 тест.

## Prompt 2
validators.py-ийн docstring болон кодыг харьцуул.
Код спецификациас зөрвөл тестийг спецификацийн
дагуу бич. Boundary болон negative тест нэм.

## AI гаралт
tests_ai/test_validators.py
Нийт 19 тест боловсруулсан.

## Илрүүлсэн зөрүү
1. @ тэмдэгтийн тоог шалгаагүй.
2. Домэйн хэсэгт цэг байгаа эсэхийг шалгаагүй.
3. И-мэйлийн эхний хэсэг хоосон эсэхийг шалгаагүй.

## Анхны validators.py
```python
"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ (бизнесийн шаардлага):
  is_valid_email(email):
    1. '@' тэмдэгт яг НЭГ байх ёстой.
    2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой (домэйн: b.co г.м).
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг (дотоод тестийн домэйн тул) хүлээж авахгүй.
    Бүгд биелвэл True, эс бөгөөс False.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй

АНХААР: Хэрэгжүүлэлт спецификациас зөрсөн байж болно —
AI-гаар тест бичүүлээд аль нь буруугаа олох нь таны ажил.
"""


def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```
