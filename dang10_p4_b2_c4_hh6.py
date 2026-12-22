# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang10_p4_b2_c4_hh6(self):
    k = random.choice([3, 4, 5])
    a = random.randint(4, 10)
    d1 = random.choice([6, 8])
    d2 = random.choice([4, 6])
    L = k * d1
    W = d2
    dt_hcn = L * W
    dt_k_ht = dt_hcn // 2
    tong_cv_ht = k * 4 * a
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) rectangle (6,1.6);\n'
        '\\draw[line width=1pt] (0,0.8)--(1,1.6)--(2,0.8)--(1,0)--cycle;\n'
        '\\draw[line width=1pt] (2,0.8)--(3,1.6)--(4,0.8)--(3,0)--cycle;\n'
        '\\draw[line width=1pt] (4,0.8)--(5,1.6)--(6,0.8)--(5,0)--cycle;\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Trong một hình chữ nhật dài $L$, rộng $W$, người ta đặt nối tiếp $k$ hình thoi giống hệt nhau chạm khít vào các cạnh của hình chữ nhật (hình minh họa trường hợp $k = 3$). Mỗi hình thoi có cạnh $a$, đường chéo nằm ngang $d_1$ và đường chéo thẳng đứng $d_2$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy viết biểu thức tính chiều dài $L$, chiều rộng $W$ của hình chữ nhật và tổng chu vi của $k$ hình thoi theo $k, a, d_1, d_2$.\n'
        '\\item Chứng minh rằng diện tích phần nằm bên ngoài $k$ hình thoi (nhưng bên trong hình chữ nhật) luôn bằng tổng diện tích của $k$ hình thoi đó.\n'
        '\\item Áp dụng với $k = %s, a = %s\\text{ cm}, d_1 = %s\\text{ cm}, d_2 = %s\\text{ cm}$, hãy tính chu vi hình chữ nhật, tổng chu vi $k$ hình thoi và diện tích phần nằm ngoài $k$ hình thoi.\n'
        '\\end{enumEX}' % (tikz, k, a, d1, d2)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chiều dài hình chữ nhật bằng tổng độ dài $k$ đường chéo ngang: $L = k \\cdot d_1$.\\\\\n'
        'Chiều rộng hình chữ nhật bằng độ dài đường chéo thẳng đứng: $W = d_2$.\\\\\n'
        'Tổng chu vi của $k$ hình thoi là: $4 \\cdot k \\cdot a$.\n'
        '\\item Chia hình chữ nhật thành $k$ hình chữ nhật nhỏ, mỗi hình chứa vừa khít $1$ hình thoi.\\\\\n'
        'Hai đường chéo của hình thoi chia hình chữ nhật nhỏ đó thành $8$ tam giác vuông bằng nhau, trong đó có $4$ tam giác nằm trong hình thoi và $4$ tam giác nằm ngoài hình thoi.\\\\\n'
        'Do đó ở mỗi ô, diện tích phần ngoài hình thoi bằng diện tích hình thoi, suy ra với cả $k$ hình thì tổng diện tích phần ngoài luôn bằng tổng diện tích $k$ hình thoi (và cùng bằng một nửa diện tích hình chữ nhật lớn).\n'
        '\\item Với $k = %s, a = %s\\text{ cm}, d_1 = %s\\text{ cm}, d_2 = %s\\text{ cm}$:\\\\\n'
        '- $L = %s \\cdot %s = %s\\text{ (cm)}$, $W = %s\\text{ cm}$.\\\\\n'
        '- Chu vi hình chữ nhật là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        '- Tổng chu vi $%s$ hình thoi là: $4 \\cdot %s \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        '- Diện tích phần nằm ngoài $%s$ hình thoi là: $(%s \\cdot %s) : 2 = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}' % (
            k, a, d1, d2,
            k, d1, L, W,
            L, W, 2 * (L + W),
            k, k, a, tong_cv_ht,
            k, L, W, dt_k_ht
        )
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
