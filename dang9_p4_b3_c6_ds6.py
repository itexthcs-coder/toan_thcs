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

def bt_dang9_p4_b3_c6_ds6(self):
    # Dạng 9: Cộng và trừ hai hỗn số dương bằng hai cách (đổi về phân số vs tách phần nguyên - phần phân số)
    while True:
        b1, b2 = random.sample([3, 4, 5, 6, 8], 2)
        q1 = random.randint(3, 6)
        q2 = random.randint(1, q1 - 1)
        r1 = random.choice([i for i in range(1, b1) if math.gcd(i, b1) == 1])
        r2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        fp1 = Fraction(r1, b1)
        fp2 = Fraction(r2, b2)
        # Chon fp1 > fp2 de phep tru theo cach 2 khong can muon 1
        if fp1 > fp2:
            f1 = Fraction(q1 * b1 + r1, b1)
            f2 = Fraction(q2 * b2 + r2, b2)
            f_sum = f1 + f2
            f_diff = f1 - f2
            if f_sum.denominator > 1 and f_diff.denominator > 1:
                break

    fp_sum = fp1 + fp2
    fp_diff = fp1 - fp2
    qs, rs = f_sum.numerator // f_sum.denominator, f_sum.numerator % f_sum.denominator
    qd, rd = f_diff.numerator // f_diff.denominator, f_diff.numerator % f_diff.denominator

    noidungcauhoi = ('''Cho hai hỗn số dương $A = %s\\dfrac{%s}{%s}$ và $B = %s\\dfrac{%s}{%s}$.
\\begin{enumEX}[a)]{1}
\\item Tính tổng $A + B$ bằng cách đổi các hỗn số sang phân số (viết kết quả dưới dạng phân số tối giản và hỗn số dương).
\\item Tính hiệu $A - B$ bằng \\textbf{hai cách} (Cách 1: Đổi sang phân số; Cách 2: Lấy phần nguyên trừ phần nguyên, phần phân số trừ phần phân số).
\\end{enumEX}''' % (q1, r1, b1, q2, r2, b2))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đổi sang phân số: $A = \\dfrac{%s}{%s}$ và $B = \\dfrac{%s}{%s}$.\\\\
Khi đó $A + B = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$.
\\item \\textbf{Cách 1 (Đổi sang phân số):}\\\\
$A - B = \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$.\\\\
\\textbf{Cách 2 (Tách phần nguyên và phần phân số):}\\\\
Vì $\\dfrac{%s}{%s} > \\dfrac{%s}{%s}$ nên:\\\\
$A - B = (%s - %s) + \\left(\\dfrac{%s}{%s} - \\dfrac{%s}{%s}\\right) = %s + \\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        f1.numerator, f1.denominator, f2.numerator, f2.denominator,
        f1.numerator, f1.denominator, f2.numerator, f2.denominator, f_sum.numerator, f_sum.denominator, qs, rs, f_sum.denominator,
        f1.numerator, f1.denominator, f2.numerator, f2.denominator, f_diff.numerator, f_diff.denominator, qd, rd, f_diff.denominator,
        r1, b1, r2, b2,
        q1, q2, r1, b1, r2, b2, q1 - q2, fp_diff.numerator, fp_diff.denominator, qd, rd, f_diff.denominator
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
