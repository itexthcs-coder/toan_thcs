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

def bt_dang19_p3_b2_c9_hh7(self):
    # Dạng 19: Đếm số độ dài nguyên mét khả dĩ cho dây đèn AM từ đỉnh A xuống cạnh đáy BC cổng trại cân
    h, a = random.choice([
        (Decimal('2.4'), Decimal('5.2')),
        (Decimal('3.2'), Decimal('6.4')),
        (Decimal('2.8'), Decimal('6.1')),
        (Decimal('3.5'), Decimal('7.3')),
    ])
    low_int = int(h) + 1
    high_int = int(a)
    cnt = high_int - low_int + 1
    kq_str = str(cnt)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (H) at (2.0,0);\n'
        '\\coordinate (M) at (2.9,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (A) at (2.0,2.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (A)--(M);\n'
        '\\draw[line width=1pt] (2.25,0)--(2.25,0.25)--(2,0.25);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một cổng trại hình tam giác cân $ABC$ có hai thanh bên $AB = AC = %s\\text{ m}$ và khoảng cách từ đỉnh $A$ xuống thanh ngang đáy $BC$ là $AH = %s\\text{ m}$ ($H \\in BC$). Người ta căng một dây đèn từ đỉnh $A$ xuống một điểm $M$ nằm giữa $B$ và $C$ ($M \\neq H$). Hỏi có tất cả bao nhiêu độ dài nguyên mét mà dây đèn $AM$ có thể nhận được? %s'
                     % (fmt_num(a), fmt_num(h), tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $M \\neq H$ nằm trên $BC$ còn $AH \\perp BC$ nên $AM > AH = %s\\text{ m}$.\\\\\n'
               'Mặt khác, với $M$ nằm giữa $B$ và $C$ ($M \\neq H$), một trong hai góc $\\widehat{AMB}, \\widehat{AMC}$ là góc tù, suy ra $AM < AB = AC = %s\\text{ m}$.\\\\\n'
               'Vậy $%s < AM < %s$. Các giá trị nguyên mét thỏa mãn là $%s; \\dots; %s$, gồm tất cả $%s$ độ dài.'
               % (fmt_num(h), fmt_num(a), fmt_num(h), fmt_num(a), low_int, high_int, cnt))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
