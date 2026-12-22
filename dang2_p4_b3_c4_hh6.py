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

def bt_dang2_p4_b3_c4_hh6(self):
    a = random.choice([4, 5, 6, 7])
    p = 4 * a
    ncv = 2 * a
    rows = []
    max_s = a * a
    pairs = []
    for r in range(1, a + 1):
        d = ncv - r
        s = d * r
        pairs.append((d, r, s))
        rows.append('$%s\\text{ cm}$ & $%s\\text{ cm}$ & $%s\\text{ cm}^2$ \\\\' % (d, r, s))
    table_body = '\n'.join(rows)
    case_str = ', '.join(['$%s\\text{ cm} \\times %s\\text{ cm}$' % (d, r) for d, r, _ in pairs])

    noidungcauhoi = (
        'Dùng một sợi dây thép dài $%s\\text{ cm}$ uốn kín thành một hình chữ nhật có độ dài hai cạnh là các số tự nhiên (tính theo đơn vị $\\text{cm}$, coi hình vuông cũng là một hình chữ nhật đặc biệt).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính nửa chu vi và liệt kê tất cả các cặp kích thước (chiều dài, chiều rộng) có thể của hình chữ nhật đó.\n'
        '\\item Lập bảng tính diện tích tương ứng với từng trường hợp trên và cho biết hình có kích thước nào thì diện tích đạt giá trị lớn nhất.\n'
        '\\end{enumEX}' % p
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nửa chu vi hình chữ nhật (tổng chiều dài và chiều rộng) là: $%s : 2 = %s\\text{ (cm)}$.\\\\\n'
        'Vì chiều dài lớn hơn hoặc bằng chiều rộng và hai cạnh đều là số tự nhiên nên ta có $%s$ cặp kích thước là: %s.\n'
        '\\item Bảng tính diện tích tương ứng với từng cặp kích thước:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|}\n'
        '\\hline\n'
        'Chiều dài & Chiều rộng & Diện tích \\\\\n'
        '\\hline\n'
        '%s\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Nhìn vào bảng trên, diện tích đạt giá trị lớn nhất bằng $%s\\text{ cm}^2$ khi chiều dài và chiều rộng cùng bằng $%s\\text{ cm}$ (tức là khi uốn thành hình vuông).\n'
        '\\end{enumEX}' % (p, ncv, len(pairs), case_str, table_body, max_s, a)
    )
    return pack_essay(noidungcauhoi, loigiai)
