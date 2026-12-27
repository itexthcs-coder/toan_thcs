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

def bt_dang15_p4_b2_c6_ds6(self):
    # Dạng 15: Chứng minh bất đẳng thức a/b < (a + m)/(b + m) với 0 < a < b, m > 0 và vận dụng so sánh phân số lớn
    a0 = random.randint(2015, 2024)
    d0 = random.choice([3, 5, 7, 9])
    b0 = a0 + d0
    m0 = random.randint(10, 35)
    a1, b1 = a0 + m0, b0 + m0

    noidungcauhoi = ('''Cho hai số nguyên dương $a, b$ thỏa mãn $a < b$ và một số nguyên dương $m$.
\\begin{enumEX}[a)]{1}
\\item Bằng cách quy đồng mẫu số hai phân số $\\dfrac{a}{b}$ và $\\dfrac{a + m}{b + m}$, hãy chứng minh rằng $\\dfrac{a}{b} < \\dfrac{a + m}{b + m}$.
\\item Vận dụng kết quả câu a), hãy so sánh hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ mà không cần tính tích chéo.
\\end{enumEX}''' % (a0, b0, a1, b1))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Vì $b > 0$ và $m > 0$ nên $b + m > 0$, chọn mẫu số chung dương là $b(b + m)$.\\\\
Quy đồng mẫu số hai phân số:\\\\
$\\dfrac{a}{b} = \\dfrac{a(b + m)}{b(b + m)} = \\dfrac{ab + am}{b(b + m)}$;\\\\
$\\dfrac{a + m}{b + m} = \\dfrac{(a + m)b}{b(b + m)} = \\dfrac{ab + bm}{b(b + m)}$.\\\\
Vì $a < b$ và $m > 0$ nên $am < bm$, suy ra $ab + am < ab + bm$.\\\\
Vì mẫu chung $b(b + m) > 0$ nên $\\dfrac{ab + am}{b(b + m)} < \\dfrac{ab + bm}{b(b + m)}$, hay $\\dfrac{a}{b} < \\dfrac{a + m}{b + m}$ (điều phải chứng minh).
\\item Ta nhận thấy $%s < %s$ (cả hai đều là số nguyên dương) và $%s = %s + %s$, $%s = %s + %s$ (cùng cộng thêm $m = %s > 0$).\\\\
Áp dụng tính chất đã chứng minh ở câu a) với $a = %s$, $b = %s$, $m = %s$, ta có ngay:\\\\
$\\dfrac{%s}{%s} < \\dfrac{%s + %s}{%s + %s} = \\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        a0, b0, a1, a0, m0, b1, b0, m0, m0,
        a0, b0, m0,
        a0, b0, a0, m0, b0, m0, a1, b1
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
