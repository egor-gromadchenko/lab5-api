# Лабораторна робота №5

## Створення простого API

**Модель:** Методи Якобі та Зейделя для розв'язання систем лінійних алгебраїчних рівнянь.

**Автор:** Громадченко Єгор Віталійович
**Група:** АІ-233

У лабораторній роботі створено HTTP API на основі Flask. API містить endpoint `/calculate`, який виконує розрахунок розв'язку системи лінійних рівнянь методами Якобі або Зейделя.

## Запуск

```bash
pip install -r requirements.txt
python main.py
```

## URL-запит

```bash
curl "http://127.0.0.1:5000/calculate?method=jacobi&x1=0&x2=0&x3=0"
```

## JSON POST-запит

```bash
curl -X POST http://127.0.0.1:5000/calculate \
-H "Content-Type: application/json" \
-d '{"method":"jacobi","x0":[0,0,0]}'
```

