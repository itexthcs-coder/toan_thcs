# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

ROMAN_30 = {
    1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V',
    6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X',
    11: 'XI', 12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'XV',
    16: 'XVI', 17: 'XVII', 18: 'XVIII', 19: 'XIX', 20: 'XX',
    21: 'XXI', 22: 'XXII', 23: 'XXIII', 24: 'XXIV', 25: 'XXV',
    26: 'XXVI', 27: 'XXVII', 28: 'XXVIII', 29: 'XXIX', 30: 'XXX',
}

def bt_dang10_p4_b2_c1_ds6(self):
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1.6pt] (0,0)--(0,1.0);\n'
        '\\node[below] at (0,-0.1) {$\\text{I}$ ($1$ que)};\n'
        '\\draw[line width=1.6pt] (2.0,1.0)--(2.35,0)--(2.7,1.0);\n'
        '\\node[below] at (2.35,-0.1) {$\\text{V}$ ($2$ que)};\n'
        '\\draw[line width=1.6pt] (4.4,0)--(5.1,1.0) (4.4,1.0)--(5.1,0);\n'
        '\\node[below] at (4.75,-0.1) {$\\text{X}$ ($2$ que)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    mode = random.choice([7, 6])
    if mode == 7:
        sample_roms = ['XIV', 'XVIII', 'XXIV', 'XXIX']
        list_ans = '\\text{XVIII} ($18$), \\text{XXIII} ($23$), \\text{XXIV} ($24$), \\text{XXVI} ($26$), \\text{XXIX} ($29$)'
        ans_giai = ('Trong phạm vi từ $1$ đến $30$, xét số que tính ở phần hàng chục ($0$, $\\text{X}$ là $2$ que, $\\text{XX}$ là $4$ que, $\\text{XXX}$ là $6$ que):\\\\'
                    '- Không có chữ số hàng chục (từ $1$ đến $9$): nhiều nhất là $\\text{VIII}$ chỉ dùng $5$ que (loại).\\\\'
                    '- Có $1$ chữ số $\\text{X}$ ($2$ que): phần đơn vị cần $5$ que, chỉ có $\\text{VIII}$, được số $\\text{XVIII}$ ($18$).\\\\'
                    '- Có $2$ chữ số $\\text{X}$ ($4$ que): phần đơn vị cần $3$ que, gồm $\\text{III}, \\text{IV}, \\text{VI}, \\text{IX}$, được các số $\\text{XXIII}$ ($23$), $\\text{XXIV}$ ($24$), $\\text{XXVI}$ ($26$), $\\text{XXIX}$ ($29$).\\\\'
                    '- Có $3$ chữ số $\\text{X}$ ($6$ que): cần thêm ít nhất $1$ que thành $31 > 30$ (loại).\\\\'
                    'Vậy xếp được $5$ số La Mã là: $\\text{XVIII}$ ($18$); $\\text{XXIII}$ ($23$); $\\text{XXIV}$ ($24$); $\\text{XXVI}$ ($26$); $\\text{XXIX}$ ($29$).')
        q_roms = '$\\text{XVI}$, $\\text{XVIII}$, $\\text{XXIV}$, $\\text{XXVII}$'
        giai_a = ('- $\\text{XVI}$: $2 + 2 + 1 = 5$ que tính.\\\\'
                  '- $\\text{XVIII}$: $2 + 2 + 3 = 7$ que tính.\\\\'
                  '- $\\text{XXIV}$: $2 + 2 + 1 + 2 = 7$ que tính.\\\\'
                  '- $\\text{XXVII}$: $2 + 2 + 2 + 2 = 8$ que tính.')
    else:
        q_roms = '$\\text{XV}$, $\\text{XVII}$, $\\text{XXII}$, $\\text{XXIX}$'
        giai_a = ('- $\\text{XV}$: $2 + 2 = 4$ que tính.\\\\'
                  '- $\\text{XVII}$: $2 + 2 + 2 = 6$ que tính.\\\\'
                  '- $\\text{XXII}$: $2 + 2 + 2 = 6$ que tính.\\\\'
                  '- $\\text{XXIX}$: $2 + 2 + 1 + 2 = 7$ que tính.')
        ans_giai = ('Trong phạm vi từ $1$ đến $30$, xét theo số lượng chữ số $\\text{X}$:\\\\'
                    '- Không có $\\text{X}$ ($1$ đến $9$): nhiều nhất là $\\text{VIII}$ dùng $5$ que (loại).\\\\'
                    '- Có $1$ chữ số $\\text{X}$ ($2$ que): phần đơn vị cần $4$ que, chỉ có $\\text{VII}$, được $\\text{XVII}$ ($17$).\\\\'
                    '- Có $2$ chữ số $\\text{X}$ ($4$ que): phần đơn vị cần $2$ que, gồm $\\text{II}$ và $\\text{V}$, được $\\text{XXII}$ ($22$) và $\\text{XXV}$ ($25$).\\\\'
                    '- Có $3$ chữ số $\\text{X}$ ($6$ que): vừa đủ cho $\\text{XXX}$ ($30$).\\\\'
                    'Vậy xếp được $4$ số La Mã là: $\\text{XVII}$ ($17$); $\\text{XXII}$ ($22$); $\\text{XXV}$ ($25$); $\\text{XXX}$ ($30$).')

    noidungcauhoi = (
        """Quy ước dùng que tính để xếp các chữ số La Mã như hình vẽ dưới đây ($\\text{I}$ cần $1$ que, $\\text{V}$ cần $2$ que, $\\text{X}$ cần $2$ que):
%s
\\begin{enumEX}[a)]{1}
\\item Cho biết mỗi số La Mã sau cần bao nhiêu que tính để xếp: %s?
\\item Dùng đúng $%s$ que tính, em xếp được tất cả những số La Mã nào trong phạm vi từ $1$ đến $30$? Hãy đọc giá trị thập phân của các số đó.
\\end{enumEX}"""
        % (tikz, q_roms, str(mode))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Số que tính cần dùng để xếp từng số là:\\\\
%s
\\item %s
\\end{enumEX}"""
        % (giai_a, ans_giai)
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
