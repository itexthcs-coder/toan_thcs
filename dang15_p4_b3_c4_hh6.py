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
        s = format((Decimal(val.numerator) / Decimal(val.denominator)).normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val)


def fmt_int(n):
    return format(int(n), ',').replace(',', '\\,')


def pack_essay(noidungcauhoi, loigiai):
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

def bt_dang15_p4_b3_c4_hh6(self):
    n_list = [12, 16, 18, 20, 24]
    n = random.choice(n_list)
    a = randint(2, 5)
    s_tong = n * a * a
    rows = []
    cases = []
    for r in range(1, int(math.isqrt(n)) + 1):
        if n % r == 0:
            d = n // r
            d_cm = d * a
            r_cm = r * a
            cv = 2 * (d_cm + r_cm)
            cases.append((d, r, d_cm, r_cm, cv))
            rows.append('$%s \\times %s$ ô & $%s\\text{ cm} \\times %s\\text{ cm}$ & $%s\\text{ cm}$ \\\\' % (d, r, d_cm, r_cm, cv))
    table_body = '\n'.join(rows)
    best = min(cases, key=lambda it: it[4])
    worst = max(cases, key=lambda it: it[4])

    noidungcauhoi = (
        'Có $%s$ tấm bìa hình vuông bằng nhau, mỗi tấm có cạnh bằng $%s\\text{ cm}$. '
        'Người ta ghép khít cả $%s$ tấm bìa đó (không chồng lên nhau) để tạo thành một hình chữ nhật lớn.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính diện tích của hình chữ nhật ghép được và liệt kê tất cả các cách ghép tạo thành hình chữ nhật có kích thước khác nhau.\n'
        '\\item Lập bảng tính chu vi của từng hình chữ nhật ghép được và chỉ ra cách ghép có chu vi nhỏ nhất, chu vi lớn nhất.\n'
        '\\end{enumEX}' % (n, a, n)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Diện tích mỗi hình vuông nhỏ là $%s^2 = %s\\text{ (cm}^2\\text{)}$, nên diện tích hình chữ nhật ghép được luôn bằng $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Phân tích số $%s$ thành tích của hai số tự nhiên (số hàng và số cột) cho ta $%s$ cách ghép hình chữ nhật khác nhau (xem ở cột thứ nhất trong bảng dưới đây).\n'
        '\\item Bảng tính kích thước và chu vi theo từng cách ghép:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|}\n'
        '\\hline\n'
        'Số ô (dài $\\times$ rộng) & Kích thước ($\\text{cm}$) & Chu vi ($\\text{cm}$) \\\\\n'
        '\\hline\n'
        '%s\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Vậy chu vi nhỏ nhất là $%s\\text{ cm}$ (khi ghép $%s \\times %s$ ô) và chu vi lớn nhất là $%s\\text{ cm}$ (khi ghép $%s \\times %s$ ô thành một dải thẳng hàng).\n'
        '\\end{enumEX}' % (a, a * a, n, a * a, s_tong, n, len(cases), table_body,
           best[4], best[0], best[1], worst[4], worst[0], worst[1])
    )
    return pack_essay(noidungcauhoi, loigiai)
