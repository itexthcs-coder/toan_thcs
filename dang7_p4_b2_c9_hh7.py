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

def bt_dang7_p4_b2_c9_hh7(self):
    h, m_min = random.choice([(6, 5), (8, 5), (10, 6)])
    am_val = 2 * m_min - 1
    an_val = 3 * m_min - 5
    rhs1 = Fraction(h + 1, 2)

    def fmt_fr(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        return fmt_num(Decimal(str(fr.numerator / fr.denominator)))

    noidungcauhoi = (
        'Từ điểm $A$ nằm ngoài đường thẳng $d$, kẻ đường vuông góc $AH = %s\\text{ cm}$ ($H \\in d$). Trên một tia gốc $H$ nằm trên $d$, lấy hai điểm $M, N$ sao cho $M$ nằm giữa $H$ và $N$. Biết $AM = (2m - 1)\\text{ cm}$ và $AN = (3m - 5)\\text{ cm}$ với $m$ là số nguyên.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm các điều kiện của $m$ để đoạn thẳng $AM > AH$ và $AN > AM$.\n'
        '\\item Tìm giá trị nguyên nhỏ nhất của $m$ thỏa mãn cả hai điều kiện trên, tính độ dài $AM, AN$ khi đó và kiểm chứng rằng $AM + AN > 2AH$.\n'
        '\\end{enumEX}'
        % h
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $AH$ là đường vuông góc còn $AM$ là đường xiên nên ta phải có $AM > AH \\Leftrightarrow 2m - 1 > %s \\Leftrightarrow 2m > %s \\Leftrightarrow m > %s$.\\\\\n'
        'Vì $M$ nằm giữa $H$ và $N$ trên cùng một tia gốc $H$ nên $\\widehat{AMN}$ là góc tù, suy ra $AN > AM \\Leftrightarrow 3m - 5 > 2m - 1 \\Leftrightarrow m > 4$.\n'
        '\\item Kết hợp hai điều kiện $m > %s$, $m > 4$ và $m \\in \\mathbb{Z}$, giá trị nguyên nhỏ nhất của $m$ là $m = %s$.\\\\\n'
        'Khi $m = %s$, ta có $AM = 2 \\cdot %s - 1 = %s\\text{ cm}$ và $AN = 3 \\cdot %s - 5 = %s\\text{ cm}$.\\\\\n'
        'Kiểm chứng: $AM + AN = %s + %s = %s\\text{ cm} > %s\\text{ cm} = 2AH$.\n'
        '\\end{enumEX}'
        % (h, h + 1, fmt_fr(rhs1), fmt_fr(rhs1), m_min, m_min, m_min, am_val, m_min, an_val, am_val, an_val, am_val + an_val, 2 * h)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
