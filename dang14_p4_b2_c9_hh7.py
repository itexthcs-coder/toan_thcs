# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang14_p4_b2_c9_hh7(self):
    bh, hc, bc = random.choice([
        (Decimal('1.8'), Decimal('2.4'), Decimal('3.0')),
        (Decimal('2.4'), Decimal('3.2'), Decimal('4.0')),
        (Decimal('3.6'), Decimal('4.8'), Decimal('6.0')),
    ])
    ab = random.choice([Decimal('2.5'), Decimal('3.5'), Decimal('4.2')])
    cd = ab + hc
    p_bhc = bh + hc + bc

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (H) at (2.5,0);\n'
        '\\coordinate (C) at (4.5,0);\n'
        '\\coordinate (A) at (0,2.2);\n'
        '\\coordinate (B) at (2.5,2.2);\n'
        '\\coordinate (M) at (3.6,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (B)--(H) (B)--(M);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25) (2.5,0.25)--(2.75,0.25)--(2.75,0);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình thang vuông $ABCD$ ($\\widehat{A} = \\widehat{D} = 90^{\\circ}$) có $AB = %s\\text{ cm}$, $AD = %s\\text{ cm}$ và $CD = %s\\text{ cm}$. Kẻ $BH \\perp CD$ tại $H$ (biết $H$ nằm giữa $D$ và $C$, với $DH = AB$ và $BH = AD$). Lấy điểm $M$ nằm trên cạnh $CD$ ($M \\neq H$). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài $HC$ và độ dài cạnh bên $BC$ biết chu vi tam giác $BHC$ bằng $%s\\text{ cm}$.\n'
        '\\item Giải thích vì sao với mọi điểm $M \\in CD$ ($M \\neq H$) thì $BM > AD$, và kiểm tra tính hợp lí của kết quả $BC > BH$ vừa tính được.\n'
        '\\end{enumEX}'
        % (fmt_num(ab), fmt_num(bh), fmt_num(cd), tikz, fmt_num(p_bhc))
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $H$ nằm giữa $D$ và $C$ và $DH = AB = %s\\text{ cm}$ nên $HC = CD - DH = %s - %s = %s\\text{ cm}$.\\\\\n'
        'Khoảng cách từ $B$ đến $CD$ là $BH = AD = %s\\text{ cm}$.\\\\\n'
        'Từ chu vi tam giác $BHC$ bằng $%s\\text{ cm}$, ta có $BC = %s - (%s + %s) = %s\\text{ cm}$.\n'
        '\\item Vì $BH \\perp CD$ tại $H$ nên với mọi điểm $M \\in CD$ ($M \\neq H$), $BM$ là đường xiên còn $BH$ là đường vuông góc, suy ra $BM > BH = AD = %s\\text{ cm}$.\\\\\n'
        'Trong trường hợp $M \\equiv C$, ta thấy $BC = %s\\text{ cm} > %s\\text{ cm} = BH$, hoàn toàn phù hợp với quan hệ đường vuông góc và đường xiên.\n'
        '\\end{enumEX}'
        % (fmt_num(ab), fmt_num(cd), fmt_num(ab), fmt_num(hc), fmt_num(bh),
           fmt_num(p_bhc), fmt_num(p_bhc), fmt_num(bh), fmt_num(hc), fmt_num(bc),
           fmt_num(bh), fmt_num(bc), fmt_num(bh))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
