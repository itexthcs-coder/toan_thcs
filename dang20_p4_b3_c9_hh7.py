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

def bt_dang20_p4_b3_c9_hh7(self):
    P = random.choice([28, 32, 40])
    half_P = P // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (4.2,0.2);\n'
        '\\coordinate (C) at (3.5,2.7);\n'
        '\\coordinate (D) at (0.5,2.4);\n'
        '\\coordinate (O) at (1.92,1.35);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(C) (B)--(D);\n'
        '\\fill (A) circle (1pt) node[below left] {$A$};\n'
        '\\fill (B) circle (1pt) node[below right] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (D) circle (1pt) node[above left] {$D$};\n'
        '\\fill (O) circle (1pt) node[above] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một sân khấu ngoài trời hình tứ giác $ABCD$ có chu vi bằng $%s\\text{ m}$. Đội kĩ thuật căng hai dây cáp theo hai đường chéo $AC$ và $BD$ cắt nhau tại $O$ để treo đèn chiếu sáng. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh tổng chiều dài hai dây cáp $AC + BD$ thỏa mãn $%s\\text{ m} < AC + BD < %s\\text{ m}$.\n'
        '\\item Cửa hàng có hai cuộn dây cáp: Cuộn 1 dài đúng $%s\\text{ m}$ và Cuộn 2 dài đúng $%s\\text{ m}$. Hỏi cuộn nào chắc chắn không đủ, cuộn nào chắc chắn đủ để căng cả hai đường chéo $AC$ và $BD$? Giải thích.\n'
        '\\end{enumEX}'
        % (P, tikz, half_P, P, half_P, P)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Áp dụng bất đẳng thức tam giác cho $\\Delta ABC, \\Delta ADC$: $2AC < AB + BC + CD + DA = %s\\text{ m} \\Rightarrow AC < %s\\text{ m}$. Tương tự $BD < %s\\text{ m}$, suy ra $AC + BD < %s\\text{ m}$.\\\\\n'
        'Áp dụng bất đẳng thức tam giác cho bốn tam giác $OAB, OBC, OCD, ODA$ rồi cộng vế theo vế: $2(AC + BD) > %s\\text{ m} \\Rightarrow AC + BD > %s\\text{ m}$.\\\\\n'
        'Vậy $%s\\text{ m} < AC + BD < %s\\text{ m}$.\n'
        '\\item Vì $AC + BD > %s\\text{ m}$ nên Cuộn 1 dài $%s\\text{ m}$ chắc chắn không đủ căng hai đường chéo.\\\\\n'
        'Vì $AC + BD < %s\\text{ m}$ nên Cuộn 2 dài $%s\\text{ m}$ luôn dài hơn tổng hai đường chéo, do đó chắc chắn đủ (và còn dư) để căng cả hai đường chéo.\n'
        '\\end{enumEX}'
        % (P, half_P, half_P, P, P, half_P, half_P, P, half_P, half_P, P, P)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
