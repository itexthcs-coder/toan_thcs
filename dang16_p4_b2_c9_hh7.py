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

def bt_dang16_p4_b2_c9_hh7(self):
    oa, ob, oc, t1 = random.choice([
        (16, 20, 26, 8),
        (18, 24, 30, 12),
        (15, 21, 27, 10),
    ])
    v = Fraction(oa, t1)
    t2 = Fraction(ob, 1) / v
    t3 = Fraction(oc, 1) / v
    tdiff = t3 - t2

    def fmt_fr_dec(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        if fr.denominator in (2, 4, 5, 10):
            return fmt_num(Decimal(str(fr.numerator / fr.denominator)))
        return fmt_num(fr)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L) at (-0.6,2.4);\n'
        '\\coordinate (R) at (4.6,2.4);\n'
        '\\coordinate (A) at (0.6,2.4);\n'
        '\\coordinate (B) at (2.2,2.4);\n'
        '\\coordinate (C) at (3.9,2.4);\n'
        '\\coordinate (O) at (0.6,0);\n'
        '\\draw[line width=1pt] (L)--(R) (-0.6,0)--(4.6,0) (O)--(A) (O)--(B) (O)--(C);\n'
        '\\draw[line width=1pt] (0.6,2.15)--(0.85,2.15)--(0.85,2.4);\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[above] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một bể bơi hình chữ nhật có chiều rộng (khoảng cách vuông góc $OA$) bằng $%s\\text{ m}$. Bạn Nam xuất phát tại $O$ bên thành bể và bơi sang thành bể đối diện dọc theo một trong ba đường $OA$, $OB = %s\\text{ m}$, $OC = %s\\text{ m}$ ($B$ nằm giữa $A$ và $C$, $OA \\perp AC$) với cùng vận tốc không đổi. Biết nếu bơi theo đường $OA$ thì bạn Nam hết đúng $%s$ giây. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao đường bơi $OA$ ngắn nhất và chứng minh $OB < OC$.\n'
        '\\item Tính vận tốc bơi của bạn Nam, thời gian bơi theo đường $OB$, đường $OC$ và cho biết bơi theo đường $OB$ nhanh hơn đường $OC$ bao nhiêu giây?\n'
        '\\end{enumEX}'
        % (oa, ob, oc, t1, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $OA \\perp AC$ tại $A$ nên $OA$ là đường vuông góc còn $OB, OC$ là các đường xiên kẻ từ $O$ đến thành bể $AC$, do đó $OA$ là đường bơi ngắn nhất ($OA < OB$ và $OA < OC$).\\\\\n'
        'Vì $B$ nằm giữa $A$ và $C$ nên trong $\\Delta OAB$ vuông tại $A$ có $\\widehat{OBA}$ nhọn, suy ra góc kề bù $\\widehat{OBC}$ là góc tù. Trong $\\Delta OBC$ tù tại $B$ nên $OB < OC$.\n'
        '\\item Vận tốc bơi của bạn Nam là $v = \\dfrac{%s}{%s} = %s\\text{ m/s}$.\\\\\n'
        'Thời gian bơi theo đường $OB$ là $t_{OB} = \\dfrac{%s}{%s} = %s$ giây.\\\\\n'
        'Thời gian bơi theo đường $OC$ là $t_{OC} = \\dfrac{%s}{%s} = %s$ giây.\\\\\n'
        'Vậy bơi theo đường $OB$ nhanh hơn đường $OC$ là $%s - %s = %s$ giây.\n'
        '\\end{enumEX}'
        % (oa, t1, fmt_fr_dec(v), ob, fmt_fr_dec(v), fmt_fr_dec(t2), oc, fmt_fr_dec(v), fmt_fr_dec(t3),
           fmt_fr_dec(t3), fmt_fr_dec(t2), fmt_fr_dec(tdiff))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
