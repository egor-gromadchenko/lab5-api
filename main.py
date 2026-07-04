# Модель: Методи Якобі та Зейделя для розв'язання СЛАР (5 семестр)
# Автор: Громадченко Єгор Віталійович, група АІ-233

import os

import numpy as np
from flask import Flask, jsonify, request


app = Flask(__name__)

EPS = 1e-4
MAX_ITER = 10000


# Система лінійних алгебраїчних рівнянь:
#
# 10x1 +  x2 +  x3 = 12
#  2x1 + 10x2 +  x3 = 13
#  2x1 +  2x2 + 10x3 = 14
#
# Точний розв'язок: x1 = 1, x2 = 1, x3 = 1

A = np.array([
    [10.0, 1.0, 1.0],
    [2.0, 10.0, 1.0],
    [2.0, 2.0, 10.0]
])

b = np.array([12.0, 13.0, 14.0])


# -------------------------------------------------
# МЕТОД ПРОСТОЇ ІТЕРАЦІЇ (ЯКОБІ)
# -------------------------------------------------

def jacobi(A, b, x0, eps=EPS, max_iter=MAX_ITER):
    n = len(A)

    x = x0.copy()
    x_new = x0.copy()

    iteration = 0

    while iteration < max_iter:

        for i in range(n):
            s = np.dot(A[i], x) - A[i][i] * x[i]

            x_new[i] = (
                b[i] - s
            ) / A[i][i]

        error = np.linalg.norm(
            x_new - x,
            ord=np.inf
        )

        if error < eps:
            return x_new, iteration + 1

        x = x_new.copy()

        iteration += 1

    return x, iteration


# -------------------------------------------------
# МЕТОД ЗЕЙДЕЛЯ
# -------------------------------------------------

def seidel(A, b, x0, eps=EPS, max_iter=MAX_ITER):
    n = len(A)

    x = x0.copy()

    iteration = 0

    while iteration < max_iter:

        x_old = x.copy()

        for i in range(n):

            sum_before = np.dot(
                A[i, :i],
                x[:i]
            )

            sum_after = np.dot(
                A[i, i + 1:],
                x_old[i + 1:]
            )

            x[i] = (
                b[i]
                - sum_before
                - sum_after
            ) / A[i][i]

        error = np.linalg.norm(
            x - x_old,
            ord=np.inf
        )

        if error < eps:
            return x, iteration + 1

        iteration += 1

    return x, iteration


# -------------------------------------------------
# API ENDPOINT
# -------------------------------------------------

@app.route("/calculate", methods=["GET", "POST"])
def calculate():

    try:

        # -----------------------------------------
        # GET: параметры через URL
        # -----------------------------------------

        if request.method == "GET":

            method = request.args.get(
                "method",
                "jacobi"
            ).lower()

            x0 = np.array([
                float(request.args.get("x1", 0)),
                float(request.args.get("x2", 0)),
                float(request.args.get("x3", 0))
            ])


        # -----------------------------------------
        # POST: параметры через JSON
        # -----------------------------------------

        else:

            data = request.get_json(silent=True)

            if data is None:
                return jsonify({
                    "error": "JSON body is required"
                }), 400

            method = str(
                data.get("method", "jacobi")
            ).lower()

            x0_data = data.get(
                "x0",
                [0, 0, 0]
            )

            if not isinstance(x0_data, list):
                return jsonify({
                    "error": "x0 must be a list"
                }), 400

            if len(x0_data) != 3:
                return jsonify({
                    "error": "x0 must contain 3 numbers"
                }), 400

            x0 = np.array(
                x0_data,
                dtype=float
            )


        # -----------------------------------------
        # Выбор метода
        # -----------------------------------------

        if method == "jacobi":

            solution, iterations = jacobi(
                A,
                b,
                x0
            )

        elif method == "seidel":

            solution, iterations = seidel(
                A,
                b,
                x0
            )

        else:

            return jsonify({
                "error": "Unknown method",
                "available_methods": [
                    "jacobi",
                    "seidel"
                ]
            }), 400


        # -----------------------------------------
        # JSON-ответ
        # -----------------------------------------

        return jsonify({
            "model": "Methods of Jacobi and Seidel",
            "method": method,

            "input": {
                "x0": x0.tolist()
            },

            "solution": [
                round(float(value), 6)
                for value in solution
            ],

            "iterations": iterations,

            "epsilon": EPS
        })


    except ValueError:

        return jsonify({
            "error": "Parameters must contain valid numbers"
        }), 400


# -------------------------------------------------
# ЗАПУСК СЕРВЕРА
# -------------------------------------------------

if __name__ == "__main__":

    port = int(
        os.environ.get(
            "PORT",
            5000
        )
    )

    app.run(
        host="0.0.0.0",
        port=port
    )
