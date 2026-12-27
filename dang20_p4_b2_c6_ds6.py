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

def bt_dang20_p4_b2_c6_ds6(self):
    # Dạng 20: Bộ 5 cờ lê đường kính phân số/hỗn số: quy đồng sắp xếp, đổi hỗn số lớn nhất và kẹp giữa (TikZ)
    cfgs = [
        ([(9, 10), (4, 5), (3, 2), (6, 5), (1, 2)], 10, (11, 10)),   # 9, 8, 15, 12, 5; 11/10 = 1 1/10
        ([(7, 10), (3, 5), (3, 2), (6, 5), (2, 5)], 10, (9, 10)),  # 7, 6, 15, 12, 4
        ([(11, 12), (5, 6), (4, 3), (3, 4), (1, 2)], 12, (13, 12)) # 11, 10, 16, 9, 6
    ]
    raw, mc, bolt = random.choice(cfgs)
    disp = raw[:]
    random.shuffle(disp)

    # Bieu dien hon so cho 1 phan so > 1 trong de bai de tang da dang
    disp_strs = []
    conv_mix = []
    for t, m in disp:
        if t > m and (t, m) == (3, 2):
            disp_strs.append('1\\dfrac{1}{2}')
            conv_mix.append('$1\\dfrac{1}{2} = \\dfrac{3}{2}$')
        elif t > m and (t, m) == (4, 3):
            disp_strs.append('1\\dfrac{1}{3}')
            conv_mix.append('$1\\dfrac{1}{3} = \\dfrac{4}{3}$')
        else:
            disp_strs.append('\\dfrac{%s}{%s}' % (t, m))

    sorted_dec = sorted(raw, key=lambda x: Fraction(x[0], x[1]), reverse=True)
    largest = sorted_dec[0]
    ql, rl = largest[0] // largest[1], largest[0] % largest[1]

    # Tim hai co le lien tiep kep giua duong kinh bolt
    f_bolt = Fraction(bolt[0], bolt[1])
    upper_w, lower_w = None, None
    for i in range(len(sorted_dec) - 1):
        if Fraction(sorted_dec[i][0], sorted_dec[i][1]) > f_bolt > Fraction(sorted_dec[i + 1][0], sorted_dec[i + 1][1]):
            upper_w, lower_w = sorted_dec[i], sorted_dec[i + 1]
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\foreach \\x/\\h/\\lbl in {0/0.9/1, 1.4/1.2/2, 2.8/1.5/3, 4.2/1.8/4, 5.6/2.1/5}{\n'
        '  \\fill[black!22] (\\x,0) rectangle (\\x+0.45,\\h);\n'
        '  \\draw[line width=1pt] (\\x,0) rectangle (\\x+0.45,\\h);\n'
        '  \\node at (\\x+0.22,-0.35) {Cỡ \\lbl};\n'
        '}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    conv_all = '; '.join(['$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (t, m, t * (mc // m), mc) for t, m in disp])
    seq_dec = ';\\; '.join(['\\dfrac{%s}{%s}' % (t, m) for t, m in sorted_dec])

    noidungcauhoi = ('''Một bộ $5$ chiếc cờ lê vặn $5$ loại ốc vít có đường kính lần lượt là: $%s\\text{ (cm)}$ (minh họa thứ tự các cỡ chưa sắp xếp):
%s
\\begin{enumEX}[a)]{1}
\\item Đổi hỗn số về phân số rồi quy đồng mẫu chung nhỏ nhất cả $5$ số đo trên và sắp xếp theo thứ tự từ lớn đến bé.
\\item Viết đường kính lớn nhất dưới dạng hỗn số dương. Một ốc vít có đường kính $\\dfrac{%s}{%s}\\text{ cm}$ nằm giữa hai đường kính nào liên tiếp trong bộ cờ lê đã sắp xếp?
\\end{enumEX}''' % (';\\; '.join(disp_strs), tikz, bolt[0], bolt[1]))

    mix_note = ('Đổi hỗn số sang phân số: ' + '; '.join(conv_mix) + '.\\\\\n') if conv_mix else ''
    loigiai = ('''\\begin{enumEX}[a)]{1}
\\item %sMẫu số chung nhỏ nhất của cả $5$ phân số là $%s$.\\\\
Quy đồng mẫu chung $%s$:\\\\
%s.\\\\
So sánh các tử số, ta sắp xếp $5$ đường kính theo thứ tự từ lớn đến bé là:\\\\
$%s$.
\\item Đường kính lớn nhất là $\\dfrac{%s}{%s} = %s\\dfrac{%s}{%s}\\text{ (cm)}$.\\\\
Ta có $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$. Vì $\\dfrac{%s}{%s} > \\dfrac{%s}{%s} > \\dfrac{%s}{%s}$, nên đường kính $\\dfrac{%s}{%s}\\text{ cm}$ nằm giữa hai cỡ liên tiếp là $\\dfrac{%s}{%s}\\text{ cm}$ và $\\dfrac{%s}{%s}\\text{ cm}$.
\\end{enumEX}''' % (
        mix_note, mc, mc, conv_all, seq_dec,
        largest[0], largest[1], ql, rl, largest[1],
        bolt[0], bolt[1], bolt[0] * (mc // bolt[1]), mc,
        upper_w[0] * (mc // upper_w[1]), mc,
        bolt[0] * (mc // bolt[1]), mc,
        lower_w[0] * (mc // lower_w[1]), mc,
        bolt[0], bolt[1],
        upper_w[0], upper_w[1], lower_w[0], lower_w[1]
    ))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
