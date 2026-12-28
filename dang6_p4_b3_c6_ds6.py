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

def bt_dang6_p4_b3_c6_ds6(self):
    # Dạng 6: Tính biểu thức chứa dấu ngoặc bằng hai cách và quy tắc bỏ dấu ngoặc
    while True:
        b, d = random.sample([3, 4, 5, 6, 7], 2)
        a = random.choice([i for i in range(1, b) if math.gcd(i, b) == 1])
        c = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        e = random.choice([i for i in range(1, b) if i != a and math.gcd(i, b) == 1])
        g = random.choice([i for i in range(1, d) if math.gcd(i, d) == 1])
        in1 = Fraction(a, b) - Fraction(c, d)
        in2 = Fraction(e, b) + Fraction(g, d)
        res = in1 - in2
        if in1 != 0 and in2 != 0 and res != 0 and res.denominator > 1:
            break

    mc = math.lcm(b, d)
    g1 = Fraction(a - e, b)
    g2 = Fraction(-(c + g), d)

    noidungcauhoi = ('''Cho biểu thức $K = \\left(\\dfrac{%s}{%s} - \\dfrac{%s}{%s}\\right) - \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right)$.
\\begin{enumEX}[a)]{1}
\\item Tính giá trị của $K$ bằng cách thực hiện phép tính trong từng dấu ngoặc trước.
\\item Tính giá trị của $K$ bằng cách áp dụng quy tắc bỏ dấu ngoặc rồi nhóm các phân số có cùng mẫu số, sau đó đối chiếu kết quả hai cách.
\\end{enumEX}''' % (a, b, c, d, e, b, g, d))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item \\textbf{Cách 1 (Tính trong ngoặc trước):}\\\\
- $\\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
- $\\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Vậy $K = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\item \\textbf{Cách 2 (Áp dụng quy tắc bỏ dấu ngoặc):}\\\\
$K = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} - \\dfrac{%s}{%s} - \\dfrac{%s}{%s}$\\\\
$= \\left(\\dfrac{%s}{%s} - \\dfrac{%s}{%s}\\right) - \\left(\\dfrac{%s}{%s} + \\dfrac{%s}{%s}\\right)$\\\\
$= \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Cả hai cách làm đều cho cùng kết quả $K = \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        a, b, c, d, in1.numerator, in1.denominator,
        e, b, g, d, in2.numerator, in2.denominator,
        in1.numerator, in1.denominator, in2.numerator, in2.denominator, res.numerator, res.denominator,
        a, b, c, d, e, b, g, d,
        a, b, e, b, c, d, g, d,
        g1.numerator, g1.denominator, abs(g2.numerator), g2.denominator, res.numerator, res.denominator,
        res.numerator, res.denominator
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
