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

def bt_dang17_p4_b3_c6_ds6(self):
    # Dạng 17: Bài toán phân chia tiền lương hàng tháng và tính số tiền cụ thể (triệu đồng / nghìn đồng)
    while True:
        b1, b2 = random.sample([3, 4, 5, 6, 8, 10], 2)
        a1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        f1 = Fraction(a1, b1)
        f2 = Fraction(a2, b2)
        f_spent = f1 + f2
        f_rem = Fraction(1, 1) - f_spent
        if Fraction(1, 5) <= f_rem <= Fraction(1, 2) and f_rem.denominator > 1:
            mc = math.lcm(b1, b2)
            # Chon luong T nghin dong la boi cua mc trong [9000, 18000]
            k = random.randint(max(1, 9000 // mc), 18000 // mc)
            T = mc * k
            if T % 100 == 0:
                break

    s1 = (f1 * T).numerator
    s2 = (f2 * T).numerator
    s_rem = (f_rem * T).numerator

    noidungcauhoi = ('''Chị Chi mới đi làm và nhận được tháng lương đầu tiên. Chị dùng $\\dfrac{%s}{%s}$ số tiền lương để chi tiêu sinh hoạt trong tháng, dành $\\dfrac{%s}{%s}$ số tiền lương để mua quà biếu bố mẹ, phần còn lại chị gửi tiết kiệm.
\\begin{enumEX}[a)]{1}
\\item Tìm phân số tối giản biểu thị số phần tiền lương còn lại mà chị Chi gửi tiết kiệm.
\\item Biết tháng lương đầu tiên của chị Chi là $%s$ nghìn đồng, hãy tính số tiền cụ thể của mỗi khoản (chi tiêu, mua quà và gửi tiết kiệm).
\\end{enumEX}''' % (a1, b1, a2, b2, T))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Tổng số phần tiền lương chị Chi đã chi tiêu và mua quà là:\\\\
$\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (số tiền lương).\\\\
Số phần tiền lương còn lại chị gửi tiết kiệm chiếm:\\\\
$1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (số tiền lương).
\\item Với tổng tháng lương là $%s$ nghìn đồng, số tiền từng khoản là:\\\\
- Tiền chi tiêu sinh hoạt: $\\dfrac{%s}{%s} \\cdot %s = %s$ (nghìn đồng).\\\\
- Tiền mua quà biếu bố mẹ: $\\dfrac{%s}{%s} \\cdot %s = %s$ (nghìn đồng).\\\\
- Tiền gửi tiết kiệm: $\\dfrac{%s}{%s} \\cdot %s = %s$ (nghìn đồng).\\\\
Kiểm tra: $%s + %s + %s = %s$ (nghìn đồng).
\\end{enumEX}''' % (
        a1, b1, a2, b2, f_spent.numerator, f_spent.denominator,
        f_spent.numerator, f_spent.denominator, f_rem.numerator, f_rem.denominator,
        T,
        a1, b1, T, s1,
        a2, b2, T, s2,
        f_rem.numerator, f_rem.denominator, T, s_rem,
        s1, s2, s_rem, T
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
