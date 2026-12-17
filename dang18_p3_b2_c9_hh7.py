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

def bt_dang18_p3_b2_c9_hh7(self):
    # Dạng 18: Đếm số độ dài nguyên mét khả dĩ của lối đi AM từ góc A đến cạnh BC sân trường hình chữ nhật
    ab, ac = random.choice([
        (Decimal('3.2'), Decimal('7.4')),
        (Decimal('4.5'), Decimal('9.1')),
        (Decimal('5.4'), Decimal('9.8')),
        (Decimal('2.8'), Decimal('6.5')),
    ])
    low_int = int(ab) + 1
    high_int = int(ac)
    cnt = high_int - low_int + 1
    kq_str = str(cnt)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.4);\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (D) at (4.2,2.4);\n'
        '\\coordinate (M) at (2.1,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(M) (A)--(C);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above right] {$D$};\n'
        '\\fill (M) circle (1pt) node[below] {$M$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một sân trường hình chữ nhật $ABCD$ có chiều rộng $AB = %s\\text{ m}$ và đường chéo $AC = %s\\text{ m}$. Bạn Minh đi thẳng từ góc $A$ đến một điểm $M$ nằm giữa $B$ và $C$ trên cạnh $BC$. Hỏi có bao nhiêu giá trị nguyên mét mà đoạn đường $AM$ có thể nhận được? %s'
                     % (fmt_num(ab), fmt_num(ac), tikz))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = ('Vì $ABCD$ là hình chữ nhật nên $AB \\perp BC$ tại $B$, do đó đường xiên $AM > AB = %s\\text{ m}$.\\\\\n'
               'Mặt khác, trong $\\Delta ABM$ vuông tại $B$ có $\\widehat{AMB} < 90^{\\circ}$, suy ra góc kề bù $\\widehat{AMC} > 90^{\\circ}$. Trong $\\Delta AMC$ tù tại $M$ nên $AM < AC = %s\\text{ m}$.\\\\\n'
               'Vậy $%s < AM < %s$. Các giá trị nguyên mét có thể của $AM$ là $%s; \\dots; %s$, gồm $%s$ giá trị.'
               % (fmt_num(ab), fmt_num(ac), fmt_num(ab), fmt_num(ac), low_int, high_int, cnt))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
