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

def bt_dang7_p4_b3_c4_hh6(self):
    ab = randint(6, 12)
    ec = randint(4, 10)
    dc = ab + ec
    h = randint(6, 14)
    if (ec * h) % 2 != 0:
        h += 1
    s_hcn = ab * h
    s_bec = (ec * h) // 2
    s_thang = s_hcn + s_bec
    half_s_hcn = s_hcn // 2
    if half_s_hcn % h == 0:
        pass
    # Đảm bảo ab chẵn để DK = ab luôn nguyên (nhưng K trên DC sao cho S_ADK = 1/2 * S_ABED -> 1/2 * DK * h = 1/2 * ab * h -> DK = ab luôn nguyên!)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0); \\coordinate (E) at (2.0,0); \\coordinate (C) at (3.6,0);\n'
        '\\coordinate (B) at (2.0,2.0); \\coordinate (A) at (0,2.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt, dashed] (B)--(E);\n'
        '\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n'
        '\\draw[line width=1pt] (0,1.78)--(0.22,1.78)--(0.22,2.0);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$}; \\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (E) circle (1pt) node[below] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình thang vuông $ABCD$ ($\\widehat{A} = \\widehat{D} = 90^\\circ$) có đáy nhỏ $AB = %s\\text{ cm}$, đáy lớn $DC = %s\\text{ cm}$ và chiều cao $AD = %s\\text{ cm}$. '
        'Điểm $E$ trên cạnh $DC$ sao cho $ABED$ là hình chữ nhật (như hình vẽ). %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính diện tích hình chữ nhật $ABED$, diện tích tam giác vuông $BEC$ và diện tích hình thang $ABCD$.\n'
        '\\item Trên cạnh $DC$ lấy điểm $K$ sao cho diện tích tam giác vuông $ADK$ bằng một nửa diện tích hình chữ nhật $ABED$. Hỏi điểm $K$ trùng với điểm đặc biệt nào trên hình vẽ và độ dài $DK$ bằng bao nhiêu $\\text{cm}$?\n'
        '\\end{enumEX}' % (ab, dc, h, tikz)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Diện tích hình chữ nhật $ABED$ là: $S_{ABED} = AB \\cdot AD = %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Ta có $EC = DC - DE = %s - %s = %s\\text{ (cm)}$ và $BE = AD = %s\\text{ cm}$.\\\\\n'
        'Diện tích tam giác vuông $BEC$ là: $S_{\\Delta BEC} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Diện tích hình thang $ABCD$ là: $S_{ABCD} = %s + %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\item Diện tích tam giác vuông $ADK$ cần bằng $\\dfrac{1}{2} S_{ABED} = %s : 2 = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Mà $S_{\\Delta ADK} = \\dfrac{1}{2} \\cdot AD \\cdot DK = \\dfrac{1}{2} \\cdot %s \\cdot DK$, suy ra $DK = (2 \\cdot %s) : %s = %s\\text{ (cm)}$.\\\\\n'
        'Vì $DE = AB = %s\\text{ cm}$ và $K$ nằm trên cạnh $DC$ nên $DK = DE$, do đó điểm $K$ trùng với điểm $E$.\n'
        '\\end{enumEX}' % (ab, h, s_hcn, dc, ab, ec, h, ec, h, s_bec, s_hcn, s_bec, s_thang,
           s_hcn, Fraction(s_hcn, 2) if s_hcn % 2 else s_hcn // 2, h, fmt_num(Fraction(s_hcn, 2)), h, ab, ab)
    )
    return pack_essay(noidungcauhoi, loigiai)
