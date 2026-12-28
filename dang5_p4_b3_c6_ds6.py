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

def bt_dang5_p4_b3_c6_ds6(self):
    # Dạng 5: Rút gọn các phân số trước khi quy đồng cộng trừ ba phân số và đổi sang hỗn số
    while True:
        b1, b2, b3 = random.sample([3, 4, 5, 6], 3)
        a1 = random.choice([i for i in range(b1 + 1, 2 * b1) if math.gcd(i, b1) == 1])
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        a3 = random.choice([i for i in range(1, b3) if math.gcd(i, b3) == 1])
        res = Fraction(a1, b1) + Fraction(a2, b2) - Fraction(a3, b3)
        if res > 1 and res.denominator > 1:
            break

    k1 = random.randint(3, 6)
    k3 = random.randint(4, 7)
    t1, m1 = a1 * k1, b1 * k1
    t2_raw, m2_raw = -a2 * 3, -b2 * 3
    t3, m3 = a3 * k3, b3 * k3

    mc = math.lcm(b1, b2, b3)
    n1, n2, n3 = a1 * (mc // b1), a2 * (mc // b2), a3 * (mc // b3)
    q_r = res.numerator // res.denominator
    r_r = res.numerator % res.denominator

    noidungcauhoi = ('''Cho biểu thức $M = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} - \\dfrac{%s}{%s}$.
\\begin{enumEX}[a)]{1}
\\item Rút gọn các phân số trong biểu thức $M$ về dạng tối giản có mẫu số dương rồi tính giá trị của $M$.
\\item Viết kết quả tìm được của $M$ dưới dạng hỗn số dương.
\\end{enumEX}''' % (t1, m1, t2_raw, m2_raw, t3, m3))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Rút gọn từng phân số về phân số tối giản có mẫu dương:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$; $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Quy đồng về mẫu số chung $\\text{BCNN}(%s, %s, %s) = %s$:\\\\
$M = \\dfrac{%s}{%s} + \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s + %s - %s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.
\\item Thực hiện phép chia $%s$ cho $%s$ được thương $%s$ và số dư $%s$, nên viết dưới dạng hỗn số dương là:\\\\
$M = %s\\dfrac{%s}{%s}$.
\\end{enumEX}''' % (
        t1, m1, a1, b1, t2_raw, m2_raw, a2, b2, t3, m3, a3, b3,
        b1, b2, b3, mc,
        n1, mc, n2, mc, n3, mc, n1, n2, n3, mc, n1 + n2 - n3, mc, res.numerator, res.denominator,
        res.numerator, res.denominator, q_r, r_r,
        q_r, r_r, res.denominator
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
