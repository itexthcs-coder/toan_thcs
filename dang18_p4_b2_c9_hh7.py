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

def bt_dang18_p4_b2_c9_hh7(self):
    ab, ac, bc = random.choice([(12, 16, 20), (15, 20, 25), (9, 12, 15)])
    P_abc = ab + ac + bc
    v = random.choice([1, Decimal('1.5'), 2])
    t_abc = Fraction(P_abc, 1) / Fraction(v)

    def fmt_fr(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        if fr.denominator in (2, 4, 5):
            return fmt_num(Decimal(str(fr.numerator / fr.denominator)))
        return fmt_num(fr)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.0,0);\n'
        '\\coordinate (C) at (0,3.0);\n'
        '\\coordinate (M) at (2.1,0);\n'
        '\\coordinate (N) at (0,1.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N);\n'
        '\\draw[line width=1pt, dashed] (N)--(B);\n'
        '\\draw[line width=1pt] (0.25,0)--(0.25,0.25)--(0,0.25);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above left] {$C$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (N) circle (1pt) node[left] {$N$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một sân chơi hình tam giác $ABC$ vuông tại $A$ có kích thước $AB = %s\\text{ m}$, $AC = %s\\text{ m}$ và $BC = %s\\text{ m}$. Các em học sinh chọn hai điểm $M$ (nằm giữa $A$ và $B$), $N$ (nằm giữa $A$ và $C$) để căng dây phân khu thành $\\Delta AMN$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh $MN < NB < BC$.\n'
        '\\item Một bạn đi bộ hết một vòng chu vi sân $\\Delta ABC$ với vận tốc $%s\\text{ m/s}$ mất bao nhiêu giây? Giải thích vì sao nếu đi hết một vòng chu vi khu $\\Delta AMN$ với cùng vận tốc thì thời gian đi sẽ ít hơn thời gian đó.\n'
        '\\end{enumEX}'
        % (ab, ac, bc, tikz, fmt_num(v))
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $\\Delta AMN$ vuông tại $A$, góc $\\widehat{AMN}$ là góc nhọn nên góc kề bù $\\widehat{NMB}$ là góc tù, suy ra trong $\\Delta NMB$ có $MN < NB$.\\\\\n'
        'Tương tự, trong $\\Delta ABN$ vuông tại $A$ có $\\widehat{ANB}$ nhọn suy ra góc kề bù $\\widehat{BNC}$ tù, nên trong $\\Delta BNC$ có $NB < BC$.\\\\\n'
        'Vậy $MN < NB < BC$.\n'
        '\\item Chu vi sân chơi $\\Delta ABC$ là $%s + %s + %s = %s\\text{ m}$.\\\\\n'
        'Thời gian bạn đi hết một vòng chu vi sân $\\Delta ABC$ là $\\dfrac{%s}{%s} = %s$ giây.\\\\\n'
        'Vì $M$ nằm giữa $A, B$ nên $AM < AB$; $N$ nằm giữa $A, C$ nên $AN < AC$; kết hợp $MN < BC$ từ câu a), suy ra chu vi $\\Delta AMN$ là $AM + AN + MN < AB + AC + BC = %s\\text{ m}$. Do đi quãng đường ngắn hơn với cùng vận tốc nên thời gian đi vòng quanh $\\Delta AMN$ ít hơn $%s$ giây.\n'
        '\\end{enumEX}'
        % (ab, ac, bc, P_abc, P_abc, fmt_num(v), fmt_fr(t_abc), P_abc, fmt_fr(t_abc))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
