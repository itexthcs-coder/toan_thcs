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

def bt_dang12_p4_b3_c4_hh6(self):
    a = randint(2, 6)
    s0 = random.choice([4, 6, 8, 9, 10])
    s_thang = 3 * s0
    s_lon = 9 * s0
    cv_lon = 9 * a

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (T) at (1.8,3.118);\n'
        '\\coordinate (L1) at (1.2,2.078); \\coordinate (R1) at (2.4,2.078);\n'
        '\\coordinate (L2) at (0.6,1.039); \\coordinate (M2) at (1.8,1.039); \\coordinate (R2) at (3.0,1.039);\n'
        '\\coordinate (B0) at (0,0); \\coordinate (B1) at (1.2,0); \\coordinate (B2) at (2.4,0); \\coordinate (B3) at (3.6,0);\n'
        '\\draw[line width=1pt] (T)--(B0)--(B3)--cycle;\n'
        '\\draw[line width=1pt] (L1)--(R1) (L2)--(R2) (L1)--(B2) (L2)--(B1) (R1)--(B1) (R2)--(B2);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho một hình tam giác đều lớn cạnh $%s\\text{ cm}$ được chia thành $9$ hình tam giác đều nhỏ bằng nhau cạnh $%s\\text{ cm}$ (như hình vẽ). Biết diện tích mỗi tam giác đều nhỏ là $%s\\text{ cm}^2$. %s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy đếm và phân loại tất cả các hình tam giác đều (theo độ dài cạnh) có trong hình vẽ.\n'
        '\\item Trong hình vẽ có tất cả bao nhiêu hình thoi cạnh $%s\\text{ cm}$ và bao nhiêu hình thang cân gồm đúng $3$ tam giác đều nhỏ ghép lại? Tính diện tích mỗi hình thang cân đó và tổng diện tích tam giác đều lớn.\n'
        '\\end{enumEX}' % (3 * a, a, s0, tikz, a)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phân loại các hình tam giác đều theo độ dài cạnh:\\\\\n'
        '- Tam giác đều cạnh $%s\\text{ cm}$: có $9$ hình (gồm $1$ hình ở tầng trên, $3$ hình ở tầng giữa, $5$ hình ở tầng đáy).\\\\\n'
        '- Tam giác đều cạnh $%s\\text{ cm}$: có $3$ hình ($1$ hình ở đỉnh trên và $2$ hình tựa trên cạnh đáy bên trái, bên phải).\\\\\n'
        '- Tam giác đều cạnh $%s\\text{ cm}$: có $1$ hình lớn bao ngoài (chu vi $%s\\text{ cm}$).\\\\\n'
        'Vậy có tất cả $9 + 3 + 1 = 13$ hình tam giác đều.\n'
        '\\item Quan sát hình vẽ:\\\\\n'
        '- Mỗi hình thoi cạnh $%s\\text{ cm}$ gồm $2$ tam giác đều nhỏ chung cạnh: có $3$ hình ở hai tầng trên (nằm giữa tầng $1$ và tầng $2$) và $6$ hình ở tầng dưới (tầng $2$ và tầng $3$, gồm $2$ hình thẳng đứng và $4$ hình nghiêng), tổng cộng có $3 + 6 = 9$ hình thoi cạnh $%s\\text{ cm}$.\\\\\n'
        '- Mỗi hình thang cân gồm $3$ tam giác đều nhỏ ghép lại: theo mỗi hướng song song với một cạnh của tam giác lớn có $1$ hình thang cân ở tầng giữa và $2$ hình thang cân sát cạnh đáy đối diện, tức mỗi hướng có $3$ hình. Cả $3$ hướng tạo thành $3 \\cdot 3 = 9$ hình thang cân loại này.\\\\\n'
        '- Diện tích mỗi hình thang cân gồm $3$ tam giác đều nhỏ là: $3 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        '- Diện tích tam giác đều lớn là: $9 \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\n'
        '\\end{enumEX}' % (a, 2 * a, 3 * a, cv_lon, a, a, s0, s_thang, s0, s_lon)
    )
    return pack_essay(noidungcauhoi, loigiai)
