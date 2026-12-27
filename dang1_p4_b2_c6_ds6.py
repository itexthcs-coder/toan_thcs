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

def bt_dang1_p4_b2_c6_ds6(self):
    # Dạng 1: Quy đồng mẫu ba phân số có chứa mẫu âm theo ba bước chuẩn rồi sắp xếp từ bé đến lớn
    while True:
        b1, b2, b3 = random.sample([3, 4, 5, 6, 8, 9, 10, 12], 3)
        mc = math.lcm(b1, b2, b3)
        if not (18 <= mc <= 72):
            continue
        a1 = random.choice([i for i in range(-b1 + 1, b1) if i != 0 and math.gcd(abs(i), b1) == 1])
        a2 = random.choice([i for i in range(1, b2) if math.gcd(i, b2) == 1])
        a3 = random.choice([i for i in range(-b3 + 1, b3) if i != 0 and math.gcd(abs(i), b3) == 1])
        # Cho phan so thu 2 co mau am (-b2), con neu a2 > 0 thi thanh am khi doi mau duong
        if random.random() < 0.5:
            t2_raw, m2_raw = a2, -b2
            a2_pos = -a2
        else:
            t2_raw, m2_raw = -a2, -b2
            a2_pos = a2
        f1 = Fraction(a1, b1)
        f2 = Fraction(a2_pos, b2)
        f3 = Fraction(a3, b3)
        if len({f1, f2, f3}) == 3:
            break

    ts1, ts2, ts3 = mc // b1, mc // b2, mc // b3
    n1, n2, n3 = a1 * ts1, a2_pos * ts2, a3 * ts3

    items = [
        (f1, '\\dfrac{%s}{%s}' % (a1, b1), n1),
        (f2, '\\dfrac{%s}{%s}' % (t2_raw, m2_raw), n2),
        (f3, '\\dfrac{%s}{%s}' % (a3, b3), n3),
    ]
    sorted_items = sorted(items, key=lambda x: x[0])
    sorted_mc_str = ' < '.join(['\\dfrac{%s}{%s}' % (it[2], mc) for it in sorted_items])
    sorted_orig_str = ' < '.join([it[1] for it in sorted_items])

    noidungcauhoi = ('''Cho ba phân số $\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$.
\\begin{enumEX}[a)]{1}
\\item Đưa phân số có mẫu âm về phân số bằng nó có mẫu dương, tìm mẫu số chung nhỏ nhất và thừa số phụ tương ứng của từng phân số.
\\item Quy đồng mẫu số cả ba phân số trên rồi sắp xếp chúng theo thứ tự từ bé đến lớn.
\\end{enumEX}''' % (a1, b1, t2_raw, m2_raw, a3, b3))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Đưa phân số có mẫu âm về mẫu số dương: $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\
Mẫu số chung nhỏ nhất của ba phân số là $\\text{BCNN}(%s, %s, %s) = %s$.\\\\
Chia mẫu chung $%s$ lần lượt cho từng mẫu riêng ta được các thừa số phụ:\\\\
- Thừa số phụ của $\\dfrac{%s}{%s}$ là $%s : %s = %s$;\\\\
- Thừa số phụ của $\\dfrac{%s}{%s}$ là $%s : %s = %s$;\\\\
- Thừa số phụ của $\\dfrac{%s}{%s}$ là $%s : %s = %s$.
\\item Nhân cả tử số và mẫu số của mỗi phân số với thừa số phụ tương ứng:\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$;\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{(%s) \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$;\\\\
$\\dfrac{%s}{%s} = \\dfrac{%s \\cdot %s}{%s \\cdot %s} = \\dfrac{%s}{%s}$.\\\\
Vì tử số $%s < %s < %s$ và mẫu chung $%s > 0$ nên $%s$.\\\\
Suy ra thứ tự từ bé đến lớn của các phân số đã cho là: $%s$.
\\end{enumEX}''' % (
        t2_raw, m2_raw, a2_pos, b2,
        b1, b2, b3, mc, mc,
        a1, b1, mc, b1, ts1,
        a2_pos, b2, mc, b2, ts2,
        a3, b3, mc, b3, ts3,
        a1, b1, a1, ts1, b1, ts1, n1, mc,
        t2_raw, m2_raw, a2_pos, b2, a2_pos, ts2, b2, ts2, n2, mc,
        a3, b3, a3, ts3, b3, ts3, n3, mc,
        sorted_items[0][2], sorted_items[1][2], sorted_items[2][2], mc,
        sorted_mc_str, sorted_orig_str
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
