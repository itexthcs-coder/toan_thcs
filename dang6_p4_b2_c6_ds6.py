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

def bt_dang6_p4_b2_c6_ds6(self):
    # Dạng 6: Đổi hai chiều phân số <-> hỗn số dương và so sánh hai giá trị
    b1 = random.choice([4, 5, 6, 7, 8, 9])
    r1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
    q1 = random.randint(2, 6)
    num1 = q1 * b1 + r1
    k1 = random.randint(2, 4)
    A1, B1 = num1 * k1, b1 * k1

    b2 = random.choice([x for x in [3, 4, 5, 6, 8] if x != b1])
    r2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
    q2 = q1  # cung phan nguyen de so sanh hay
    num2 = q2 * b2 + r2

    mc = math.lcm(b1, b2)
    n1_m, n2_m = num1 * (mc // b1), num2 * (mc // b2)
    sym = '>' if Fraction(num1, b1) > Fraction(num2, b2) else '<'

    noidungcauhoi = ('''Cho phân số $P = \\dfrac{%s}{%s}$ và hỗn số dương $Q = %s\\dfrac{%s}{%s}$.
\\begin{enumEX}[a)]{1}
\\item Rút gọn phân số $P$ rồi viết $P$ dưới dạng hỗn số dương (chỉ rõ phần nguyên và phần phân số).
\\item Viết hỗn số $Q$ dưới dạng phân số tối giản rồi so sánh $P$ và $Q$.
\\end{enumEX}''' % (A1, B1, q2, r2, b2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Chia cả tử số và mẫu số của $P$ cho ước chung lớn nhất $%s$:\\\\
$P = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Thực hiện phép chia $%s$ cho $%s$ được thương là $%s$ và số dư là $%s$ ($%s = %s \\cdot %s + %s$).\\\\
Do đó $P = %s + \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$, trong đó phần nguyên là $%s$ và phần phân số là $\\dfrac{%s}{%s} < 1$.
\\item Áp dụng quy tắc đổi hỗn số dương sang phân số:\\\\
$Q = %s\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s + %s}{%s} = \\dfrac{%s}{%s}$.\\\\
Quy đồng hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ về cùng mẫu chung $%s$:\\\\
$P = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ và $Q = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vì $%s %s %s$ nên $P %s Q$.
\\end{enumEX}''' % (
        k1, A1, B1, num1, b1,
        num1, b1, q1, r1, num1, q1, b1, r1,
        q1, r1, b1, q1, r1, b1, q1, r1, b1,
        q2, r2, b2, q2, b2, r2, b2, num2, b2,
        num1, b1, num2, b2, mc,
        num1, b1, n1_m, mc, num2, b2, n2_m, mc,
        n1_m, sym, n2_m, sym
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
