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
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang18_p4_b1_c4_hh6(self):
    a = random.choice([40, 50, 60, 80, 100])
    gia = random.choice([30, 35, 40, 45])
    tong_day_tam = 6 * a
    tien_tam = tong_day_tam * gia
    day_mot_gio = random.choice([40, 60, 80, 120])
    tg = Fraction(tong_day_tam, day_mot_gio)
    tg_str = fmt_num(tg)
    if tg.denominator in (1, 2, 4, 5, 8, 10):
        tg_str = fmt_num(Decimal(tg.numerator) / Decimal(tg.denominator))

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1.05, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (120:1.6);\n'
        '\\coordinate (B) at (60:1.6);\n'
        '\\coordinate (C) at (0:1.6);\n'
        '\\coordinate (D) at (-60:1.6);\n'
        '\\coordinate (E) at (-120:1.6);\n'
        '\\coordinate (F) at (180:1.6);\n'
        '\\draw[line width=1pt, dashed] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=1pt] (O)--(A) (O)--(B) (O)--(C) (O)--(D) (O)--(E) (O)--(F);\n'
        '\\fill (O) circle (1pt) node[below=4pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below left] {$E$};\n'
        '\\fill (F) circle (1pt) node[left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Người ta muốn đặt một trạm biến áp để kéo dây điện trực tiếp về sáu ngôi nhà nằm ở vị trí sáu đỉnh $A, B, C, D, E, F$ của một hình lục giác đều có cạnh bằng $%s\\text{ m}$ (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hỏi phải đặt trạm biến áp ở vị trí nào để khoảng cách từ trạm biến áp đến cả sáu ngôi nhà đều bằng nhau? Giải thích vì sao.\n'
        '\\item Khi đặt trạm biến áp tại vị trí đó, hãy tính khoảng cách từ trạm đến mỗi ngôi nhà và tổng chiều dài dây điện cần dùng để kéo riêng từ trạm về cả $6$ nhà.\n'
        '\\item Biết chi phí cho mỗi mét dây điện là $%s\\,000$ đồng và đội thi công kéo được trung bình $%s\\text{ m}$ dây mỗi giờ. Tính tổng tiền mua dây điện và thời gian kéo xong toàn bộ số dây đó.\n'
        '\\end{enumEX}' % (a, tikz, gia, day_mot_gio)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phải đặt trạm biến áp tại điểm $O$ là giao điểm của ba đường chéo chính $AD, BE, CF$ của hình lục giác đều $ABCDEF$.\\\\\n'
        'Vì ba đường chéo chính chia hình lục giác đều thành $6$ tam giác đều $OAB, OBC, OCD, ODE, OEF, OFA$ nên $OA = OB = OC = OD = OE = OF = AB$. Do đó khoảng cách từ $O$ đến sáu ngôi nhà đều bằng nhau.\n'
        '\\item Khoảng cách từ trạm $O$ đến mỗi ngôi nhà bằng cạnh lục giác đều là $%s\\text{ m}$.\\\\\n'
        'Tổng chiều dài dây điện kéo từ $O$ về $6$ ngôi nhà là: $6 \\cdot %s = %s\\text{ (m)}$.\n'
        '\\item Tổng tiền mua dây điện là: $%s \\cdot %s\\,000 = %s\\,000$ (đồng).\\\\\n'
        'Thời gian kéo xong toàn bộ số dây điện là: $%s : %s = %s$ (giờ).\n'
        '\\end{enumEX}' % (a, a, tong_day_tam, tong_day_tam, gia, tien_tam, tong_day_tam, day_mot_gio, tg_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
