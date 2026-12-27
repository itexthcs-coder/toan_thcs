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

def bt_dang14_p4_b1_c6_ds6(self):
    # Dạng 14: Lập tất cả các cặp phân số bằng nhau từ đẳng thức tích a.d = b.c và rút gọn tối giản
    p = random.choice([-5, -3, -2, 2, 3, 5])
    q = random.choice([4, 7, 9])
    while math.gcd(abs(p), q) != 1:
        q = 7
    k = random.choice([-3, -2, 2, 3])
    a, b, c, d = p, q, p * k, q * k

    noidungcauhoi = (
        'Cho đẳng thức tích của bốn số nguyên: $(%s) \\cdot (%s) = (%s) \\cdot (%s)$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy lập tất cả $4$ cặp phân số bằng nhau có thể viết được từ đẳng thức trên.\n'
        '\\item Rút gọn các phân số trong từng cặp vừa lập về dạng phân số tối giản có mẫu số dương để kiểm chứng lại sự bằng nhau.\n'
        '\\end{enumEX}'
        % (a, d, b, c)
    )

    eqs = [
        (a, b, c, d),
        (a, c, b, d),
        (d, b, c, a),
        (d, c, b, a)
    ]
    lines_a = ['\\dfrac{%s}{%s} = \\dfrac{%s}{%s}' % eq for eq in eqs]
    lines_b = []
    for x1, y1, x2, y2 in eqs:
        fr = Fraction(x1, y1)
        lines_b.append('Cặp $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ đều rút gọn về phân số tối giản có mẫu dương là $\\dfrac{%s}{%s}$' % (x1, y1, x2, y2, fr.numerator, fr.denominator))

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Theo quy tắc bằng nhau của hai phân số ($\\dfrac{x}{y} = \\dfrac{z}{t}$ nếu $x \\cdot t = y \\cdot z$), từ $(%s) \\cdot (%s) = (%s) \\cdot (%s)$ ta lập được $4$ cặp phân số bằng nhau sau:\\\\\n'
        '$%s$.\n'
        '\\item Rút gọn hai vế của từng cặp về phân số tối giản có mẫu số dương:\\\\\n'
        '- %s.\\\\\n- %s.\\\\\n- %s.\\\\\n- %s.\n'
        '\\end{enumEX}'
        % (a, d, b, c, ';\\quad '.join(lines_a), lines_b[0], lines_b[1], lines_b[2], lines_b[3])
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
