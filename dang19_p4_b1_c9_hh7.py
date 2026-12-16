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

def bt_dang19_p4_b1_c9_hh7(self):
    ang_A = random.choice([98, 105, 112, 118])
    ang_B = random.choice([32, 36, 40])
    ang_C = 180 - ang_A - ang_B
    ac = random.choice([400, 450, 500, 600])
    radius = random.choice([ac, ac - 50])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (-1.4,2.8);\n'
        '\\coordinate (M) at (-0.7,1.4);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(C);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (M) circle (1pt) node[left] {$M$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Ba khu dân cư $A, B, C$ nằm tại ba đỉnh của một tam giác có $\\widehat{A} = %s^{\\circ}$, $\\widehat{B} = %s^{\\circ}$ và khoảng cách $AC = %s\\text{ m}$. Người ta đặt một loa truyền thanh tại điểm $M$ nằm giữa $A$ và $B$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đo $\\widehat{C}$ và sắp xếp độ dài ba cạnh của $\\Delta ABC$ theo thứ tự từ lớn đến bé.\n'
        '\\item Hãy giải thích vì sao khoảng cách $MC$ luôn lớn hơn $AC$. Nếu bán kính nghe rõ tiếng loa là $%s\\text{ m}$ thì tại khu dân cư $C$ có thể nghe rõ tiếng loa không? Vì sao?\n'
        '\\end{enumEX}'
        % (ang_A, ang_B, ac, tikz, radius)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong $\\Delta ABC$, ta có $\\widehat{C} = 180^{\\circ} - (%s^{\\circ} + %s^{\\circ}) = %s^{\\circ}$.\\\\\n'
        'Vì $\\widehat{A} > \\widehat{B} > \\widehat{C}$ ($%s^{\\circ} > %s^{\\circ} > %s^{\\circ}$), nên theo định lí quan hệ giữa góc và cạnh đối diện, thứ tự độ dài ba cạnh từ lớn đến bé là $BC > AC > AB$.\n'
        '\\item Vì điểm $M$ nằm giữa $A$ và $B$ nên xét $\\Delta AMC$, góc tại đỉnh $A$ chính là $\\widehat{MAC} = \\widehat{BAC} = %s^{\\circ} > 90^{\\circ}$.\\\\\n'
        'Do $\\widehat{MAC}$ là góc tù nên trong $\\Delta AMC$, cạnh $MC$ đối diện với góc $A$ là cạnh lớn nhất, suy ra $MC > AC = %s\\text{ m}$.\\\\\n'
        'Vì khoảng cách từ loa $M$ đến $C$ lớn hơn $%s\\text{ m}$, mà bán kính nghe rõ chỉ là $%s\\text{ m}$ ($%s \\le %s < MC$), nên tại khu dân cư $C$ không thể nghe rõ tiếng loa.\n'
        '\\end{enumEX}'
        % (ang_A, ang_B, ang_C, ang_A, ang_B, ang_C, ang_A, ac, ac, radius, radius, ac)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
