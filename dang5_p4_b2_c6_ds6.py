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

def bt_dang5_p4_b2_c6_ds6(self):
    # Dạng 5: Rút gọn, phân nhóm âm/không âm và sắp xếp 5 phân số khác mẫu
    while True:
        bn1, bn2 = random.sample([3, 4, 5, 6, 8], 2)
        an1 = random.choice([i for i in range(-bn1 + 1, 0) if math.gcd(abs(i), bn1) == 1])
        an2 = random.choice([i for i in range(-bn2 + 1, 0) if math.gcd(abs(i), bn2) == 1])
        bp1, bp2 = random.sample([3, 4, 5, 6, 8], 2)
        ap1 = random.choice([i for i in range(1, bp1) if math.gcd(i, bp1) == 1])
        ap2 = random.choice([i for i in range(1, bp2) if math.gcd(i, bp2) == 1])
        fn1, fn2 = Fraction(an1, bn1), Fraction(an2, bn2)
        fp1, fp2 = Fraction(ap1, bp1), Fraction(ap2, bp2)
        if fn1 != fn2 and fp1 != fp2:
            break

    k1 = random.randint(2, 4)
    k2 = random.choice([-3, -2])
    m_z = random.choice([-7, -5, 9])

    raw_n1 = (fn1, '\\dfrac{%s}{%s}' % (an1 * k1, bn1 * k1), '\\dfrac{%s}{%s}' % (an1, bn1))
    raw_n2 = (fn2, '\\dfrac{%s}{%s}' % (-an2, -bn2), '\\dfrac{%s}{%s}' % (an2, bn2))
    raw_z = (Fraction(0), '\\dfrac{0}{%s}' % m_z, '0')
    raw_p1 = (fp1, '\\dfrac{%s}{%s}' % (ap1 * k2, bp1 * k2), '\\dfrac{%s}{%s}' % (ap1, bp1))
    raw_p2 = (fp2, '\\dfrac{%s}{%s}' % (ap2, bp2), '\\dfrac{%s}{%s}' % (ap2, bp2))

    all_items = [raw_n1, raw_n2, raw_z, raw_p1, raw_p2]
    disp = all_items[:]
    random.shuffle(disp)

    mc_n = math.lcm(bn1, bn2)
    mn1, mn2 = an1 * (mc_n // bn1), an2 * (mc_n // bn2)
    mc_p = math.lcm(bp1, bp2)
    mp1, mp2 = ap1 * (mc_p // bp1), ap2 * (mc_p // bp2)

    neg_sorted = sorted([(fn1, raw_n1[1], mn1), (fn2, raw_n2[1], mn2)], key=lambda x: x[0])
    pos_sorted = sorted([(fp1, raw_p1[1], mp1), (fp2, raw_p2[1], mp2)], key=lambda x: x[0])
    full_sorted = neg_sorted + [(Fraction(0), raw_z[1], 0)] + pos_sorted

    noidungcauhoi = ('''Cho dãy năm phân số: $%s$.
\\begin{enumEX}[a)]{1}
\\item Rút gọn các phân số chưa tối giản (đưa về mẫu số dương) và phân loại dãy trên thành hai nhóm: các phân số âm và các phân số không âm.
\\item Quy đồng mẫu từng nhóm rồi sắp xếp cả năm phân số ban đầu theo thứ tự từ bé đến lớn.
\\end{enumEX}''' % ('; '.join([x[1] for x in disp])))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Rút gọn và đưa về mẫu số dương:\\\\
$%s = %s$; $%s = %s$; $%s = 0$; $%s = %s$; giữ nguyên $%s$.\\\\
Phân nhóm:\\\\
- Nhóm các phân số âm: $%s$ và $%s$.\\\\
- Nhóm các phân số không âm: $%s$; $%s$ và $%s$.
\\item \\textbf{So sánh nhóm phân số âm} (mẫu chung $\\text{BCNN}(%s, %s) = %s$):\\\\
$%s = \\dfrac{%s}{%s}$ và $%s = \\dfrac{%s}{%s}$. Vì $%s < %s$ nên $%s < %s < 0$.\\\\
\\textbf{So sánh nhóm phân số dương} (mẫu chung $\\text{BCNN}(%s, %s) = %s$):\\\\
$%s = \\dfrac{%s}{%s}$ và $%s = \\dfrac{%s}{%s}$. Vì $%s < %s$ nên $0 < %s < %s$.\\\\
Kết hợp hai nhóm, thứ tự từ bé đến lớn là:\\\\
$%s$.
\\end{enumEX}''' % (
        raw_n1[1], raw_n1[2], raw_n2[1], raw_n2[2], raw_z[1], raw_p1[1], raw_p1[2], raw_p2[1],
        raw_n1[1], raw_n2[1], raw_z[1], raw_p1[1], raw_p2[1],
        bn1, bn2, mc_n,
        raw_n1[2], mn1, mc_n, raw_n2[2], mn2, mc_n, neg_sorted[0][2], neg_sorted[1][2], neg_sorted[0][1], neg_sorted[1][1],
        bp1, bp2, mc_p,
        raw_p1[2], mp1, mc_p, raw_p2[2], mp2, mc_p, pos_sorted[0][2], pos_sorted[1][2], pos_sorted[0][1], pos_sorted[1][1],
        ' < '.join([x[1] for x in full_sorted])
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
