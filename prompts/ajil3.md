# Ажил 3 — Self-healing

AI: ChatGPT GPT-6.2
Огноо: 2026-12-18

## Prompt

demo-v2.html DOM-д үндэслэн эвдэрсэн #loginBtn
локаторын оронд шинэ локатор санал болго.
Итгэлцлийн үндэслэлийг тайлбарла.

## AI хариулт

form.auth-form button[type="submit"]

Үндэслэл:
- auth-form нь нэвтрэлтийн формыг тодорхойлно.
- type="submit" нь форм илгээх товчийг тодорхойлно.
- Нэвтрэх гэсэн тексттэй тохирч байна.
- toHaveCount(1) ашиглан ганц элемент олдсоныг шалгана.

Итгэлцэл: өндөр, өгөгдсөн DOM-ийн хүрээнд.

## Семантик хувилбар

page.getByRole('button', { name: 'Нэвтрэх' })

Энэ локатор HTML id болон CSS class-аас хамаарахгүй.

## Шинэ UI DOM
```html
<!DOCTYPE html>
<html lang="mn">
<head><meta charset="utf-8"><title>Нэвтрэх — v2 (шинэчилсэн дизайн)</title></head>
<body>
  <header><h1>Тавтай морил</h1></header>
  <main>
    <form class="auth-form">
      <div class="field"><input name="user_email" type="email" placeholder="И-мэйл хаяг"></div>
      <div class="field"><input name="user_password" type="password" placeholder="Нууц үг"></div>
      <button class="btn btn-primary" type="submit">Нэвтрэх</button>
    </form>
  </main>
</body>
</html>
```
