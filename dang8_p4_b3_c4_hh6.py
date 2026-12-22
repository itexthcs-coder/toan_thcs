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

def bt_dang8_p4_b3_c4_hh6(self):
    data = [
        (4, Fraction(69, 10)),
        (6, Fraction(104, 10)),
        (8, Fraction(139, 10)),
        (10, Fraction(173, 10)),
        (12, Fraction(208, 10)),
    ]
    oa, bf = random.choice(data)
    bf_str = fmt_num(bf)
    cv = 6 * oa
    s_thoi = Fraction(oa) * bf / 2
    s_tg = s_thoi / 2
    s_luc = 3 * s_thoi

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (180:1.4); \\coordinate (B) at (120:1.4);\n'
        '\\coordinate (C) at (60:1.4); \\coordinate (D) at (0:1.4);\n'
        '\\coordinate (E) at (-60:1.4); \\coordinate (F) at (-120:1.4);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt] (A)--(D) (B)--(E) (C)--(F) (B)--(F);\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\fill (A) circle (1pt) node[left] {$A$}; \\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$}; \\fill (D) circle (1pt) node[right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below right] {$E$}; \\fill (F) circle (1pt) node[below left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình lục giác đều $ABCDEF$ tâm $O$ có cạnh bằng $%s\\text{ cm}$ và độ dài đoạn $BF = %s\\text{ cm}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính chu vi hình lục giác đều $ABCDEF$ và giải thích vì sao diện tích hình lục giác đều $ABCDEF$ bằng $3$ lần diện tích hình thoi $ABOF$.\n'
        '\\item Tính diện tích hình thoi $ABOF$, diện tích tam giác đều $OAB$ và diện tích hình lục giác đều $ABCDEF$.\n'
        '\\end{enumEX}' % (oa, bf_str, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Lục giác đều $ABCDEF$ có $6$ cạnh bằng nhau nên chu vi là: $6 \\cdot %s = %s\\text{ (cm)}$.\\\\\n'
        'Lục giác đều $ABCDEF$ được chia bởi ba đường chéo chính $AD, BE, CF$ thành $6$ tam giác đều bằng nhau ($OAB, OBC, OCD, ODE, OEF, OFA$).\\\\\n'
        'Trong khi đó, hình thoi $ABOF$ gồm $2$ tam giác đều $OAB$ và $OFA$ ghép lại. Vì $6 : 2 = 3$ nên diện tích hình lục giác đều $ABCDEF$ bằng $3$ lần diện tích hình thoi $ABOF$.\n'
        '\\item Hình thoi $ABOF$ có hai đường chéo là $OA = %s\\text{ cm}$ và $BF = %s\\text{ cm}$, nên diện tích là:\\\\\n'
        '$S_{ABOF} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích tam giác đều $OAB$ là: $S_{OAB} = %s : 2 = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích hình lục giác đều $ABCDEF$ là: $S_{ABCDEF} = 3 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}' % (oa, cv, oa, bf_str, oa, bf_str, fmt_num(s_thoi), fmt_num(s_thoi), fmt_num(s_tg), fmt_num(s_thoi), fmt_num(s_luc))
    )
    return pack_essay(noidungcauhoi, loigiai)
