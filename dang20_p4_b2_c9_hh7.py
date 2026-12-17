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

def bt_dang20_p4_b2_c9_hh7(self):
    h, ab, ac = random.choice([
        (Decimal('4.5'), Decimal('5.6'), Decimal('7.2')),
        (Decimal('6.0'), Decimal('7.5'), Decimal('9.4')),
        (Decimal('5.0'), Decimal('6.4'), Decimal('8.2')),
    ])
    diff_tot = ab + ac - 2 * h

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (L1) at (-0.6,2.3);\n'
        '\\coordinate (R1) at (4.8,2.3);\n'
        '\\coordinate (L2) at (-0.6,0);\n'
        '\\coordinate (R2) at (4.8,0);\n'
        '\\coordinate (A) at (0.8,2.3);\n'
        '\\coordinate (K) at (3.8,2.3);\n'
        '\\coordinate (H) at (0.8,0);\n'
        '\\coordinate (B) at (2.1,0);\n'
        '\\coordinate (C) at (3.8,0);\n'
        '\\draw[line width=1pt] (L1)--(R1) (L2)--(R2) (A)--(H) (A)--(B) (A)--(C);\n'
        '\\draw[line width=1pt, dashed] (C)--(K);\n'
        '\\draw[line width=1pt] (1.05,0)--(1.05,0.25)--(0.8,0.25) (3.55,2.3)--(3.55,2.05)--(3.8,2.05);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (K) circle (1pt) node[above] {$K$};\n'
        '\\fill (H) circle (1pt) node[below] {$H$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\node[left] at (L1) {$a$};\n'
        '\\node[left] at (L2) {$b$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Hai bờ kênh song song được mô tả bởi hai đường thẳng $a // b$. Một chiếc cầu $AH$ bắc vuông góc từ vị trí $A$ trên bờ $a$ sang vị trí $H$ trên bờ $b$ có chiều dài $AH = %s\\text{ m}$. Hai dây cáp giữ cầu buộc từ $A$ tới hai cọc $B, C$ trên bờ $b$ (sao cho $B$ nằm giữa $H$ và $C$) có độ dài lần lượt là $AB = %s\\text{ m}$ và $AC = %s\\text{ m}$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao cầu $AH$ là đoạn ngắn nhất nối $A$ tới bờ $b$ và chứng minh $AH < AB < AC$.\n'
        '\\item Kẻ cầu vuông góc thứ hai $CK \\perp a$ tại $K$ ($K \\in a$). Chứng minh $CK = %s\\text{ m}$ và tính phần dây cáp dài hơn so với hai lần chiều dài cầu (tức $AB + AC - 2AH$).\n'
        '\\end{enumEX}'
        % (fmt_num(h), fmt_num(ab), fmt_num(ac), tikz, fmt_num(h))
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $AH \\perp b$ tại $H$ nên $AH$ là đường vuông góc, còn mọi đoạn nối từ $A$ tới điểm khác $H$ trên $b$ là đường xiên, do đó $AH$ ngắn nhất và $AH < AB$.\\\\\n'
        'Vì $B$ nằm giữa $H$ và $C$ nên trong $\\Delta AHB$ vuông tại $H$ có $\\widehat{ABH}$ nhọn, suy ra góc kề bù $\\widehat{ABC}$ tù. Trong $\\Delta ABC$ tù tại $B$ nên $AB < AC$. Vậy $AH < AB < AC$.\n'
        '\\item Vì $CK \\perp a$ tại $K$ nên $\\widehat{CKA} = 90^{\\circ}$ và $AH \\perp b$ tại $H$ nên $\\widehat{AHC} = 90^{\\circ}$. Mặt khác $a // b$ nên $\\widehat{KAC} = \\widehat{HCA}$ (hai góc so le trong). Xét $\\Delta AHC$ (vuông tại $H$) và $\\Delta CKA$ (vuông tại $K$) có $AC$ chung và $\\widehat{HCA} = \\widehat{KAC}$, suy ra $\\Delta AHC = \\Delta CKA$ (cạnh huyền - góc nhọn), do đó $CK = AH = %s\\text{ m}$.\\\\\n'
        'Phần dây cáp dài hơn hai lần chiều dài cầu là: $AB + AC - 2AH = %s + %s - 2 \\cdot %s = %s\\text{ m}$.\n'
        '\\end{enumEX}'
        % (fmt_num(h), fmt_num(ab), fmt_num(ac), fmt_num(h), fmt_num(diff_tot))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
