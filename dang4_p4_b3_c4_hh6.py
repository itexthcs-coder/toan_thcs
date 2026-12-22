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

def bt_dang4_p4_b3_c4_hh6(self):
    combos = [
        (12, 8, 6, 9),
        (15, 10, 8, 12),
        (16, 12, 6, 8),
        (18, 12, 8, 12),
        (20, 15, 6, 8),
        (21, 14, 6, 9),
    ]
    ad, ab, bh, bk = random.choice(combos)
    d_hieu = ad - ab
    cv = 2 * (ad + ab)
    ncv = ad + ab
    dt = ad * bh

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0); \\coordinate (D) at (3.8,0);\n'
        '\\coordinate (B) at (1.0,2.0); \\coordinate (C) at (4.8,2.0);\n'
        '\\coordinate (H) at (1.0,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (B)--(H);\n'
        '\\draw[line width=1pt] (1.0,0.22)--(1.22,0.22)--(1.22,0);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$}; \\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình bình hành $ABCD$ có chu vi bằng $%s\\text{ cm}$. Biết cạnh $AD$ dài hơn cạnh $AB$ là $%s\\text{ cm}$ '
        'và đường cao $BH$ hạ xuống cạnh $AD$ có độ dài bằng $%s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài các cạnh của hình bình hành $ABCD$.\n'
        '\\item Tính diện tích hình bình hành $ABCD$, từ đó tìm độ dài đường cao ứng với cạnh $CD$.\n'
        '\\end{enumEX}' % (cv, d_hieu, bh, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Nửa chu vi hình bình hành $ABCD$ là: $AD + AB = %s : 2 = %s\\text{ (cm)}$.\\\\\n'
        'Độ dài cạnh $AD$ (và cạnh $BC$) là: $(%s + %s) : 2 = %s\\text{ (cm)}$.\\\\\n'
        'Độ dài cạnh $AB$ (và cạnh $CD$) là: $%s - %s = %s\\text{ (cm)}$.\n'
        '\\item Diện tích hình bình hành $ABCD$ là: $S = AD \\cdot BH = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Độ dài đường cao ứng với cạnh $CD$ là: $h = S : CD = %s : %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (cv, ncv, ncv, d_hieu, ad, ad, d_hieu, ab, ad, bh, dt, dt, ab, bk)
    )
    return pack_essay(noidungcauhoi, loigiai)
