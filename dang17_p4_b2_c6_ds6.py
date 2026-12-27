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

def bt_dang17_p4_b2_c6_ds6(self):
    # Dạng 17: Bảng chiều dài 4 mẫu cây giống (phân số lớn hơn 1 khác mẫu): quy đồng sắp xếp và đổi hỗn số
    cfgs = [
        [(7, 5), (17, 12), (4, 3), (3, 2)],
        [(5, 4), (7, 6), (13, 10), (11, 8)],
        [(11, 6), (7, 4), (19, 12), (9, 5)],
        [(9, 4), (13, 6), (17, 8), (11, 5)]
    ]
    pool = random.choice(cfgs)[:]
    names = ['Mẫu A', 'Mẫu B', 'Mẫu C', 'Mẫu D']
    random.shuffle(pool)

    mc = 1
    for t, m in pool:
        mc = math.lcm(mc, m)

    indexed = [(Fraction(t, m), t, m, nm, t * (mc // m)) for (t, m), nm in zip(pool, names)]
    sorted_desc = sorted(indexed, key=lambda x: x[0], reverse=True)
    best = sorted_desc[0]
    worst = sorted_desc[-1]

    cells = ' & '.join(['$\\dfrac{%s}{%s}$' % (it[1], it[2]) for it in indexed])
    conv_list = '; '.join(['$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (it[1], it[2], it[4], mc) for it in indexed])
    order_names = ' > '.join(['%s ($\\dfrac{%s}{%s}$)' % (it[3], it[1], it[2]) for it in sorted_desc])

    qb, rb = best[1] // best[2], best[1] % best[2]
    qw, rw = worst[1] // worst[2], worst[1] % worst[2]

    noidungcauhoi = ('''Bảng sau ghi lại chiều cao (đơn vị: đề-xi-mét) của bốn cây giống trong vườn ươm:
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|}
\\hline
\\textbf{Cây giống} & Mẫu A & Mẫu B & Mẫu C & Mẫu D \\\\
\\hline
\\textbf{Chiều cao (dm)} & %s \\\\
\\hline
\\end{tabular}
\\end{center}
\\begin{enumEX}[a)]{1}
\\item Quy đồng mẫu số bốn phân số trên về mẫu chung nhỏ nhất và sắp xếp các cây giống theo thứ tự chiều cao từ lớn đến bé.
\\item Viết chiều cao của cây cao nhất và cây thấp nhất dưới dạng hỗn số dương.
\\end{enumEX}''' % (cells))

    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Mẫu số chung nhỏ nhất của bốn phân số là $%s$.\\\\
Quy đồng mẫu chung $%s$:\\\\
%s.\\\\
So sánh các tử số sau khi quy đồng, ta sắp xếp các cây giống theo thứ tự chiều cao từ lớn đến bé là:\\\\
%s.
\\item Đổi chiều cao của cây cao nhất (%s) và cây thấp nhất (%s) sang hỗn số dương:\\\\
- %s: $\\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}\\text{ (dm)}$ (vì $%s = %s \\cdot %s + %s$).\\\\
- %s: $\\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}\\text{ (dm)}$ (vì $%s = %s \\cdot %s + %s$).
\\end{enumEX}''' % (
        mc, mc, conv_list, order_names,
        best[3], worst[3],
        best[3], best[1], best[2], qb, rb, best[2], best[1], qb, best[2], rb,
        worst[3], worst[1], worst[2], qw, rw, worst[2], worst[1], qw, worst[2], rw
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
