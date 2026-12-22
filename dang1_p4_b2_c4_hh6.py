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

def bt_dang1_p4_b2_c4_hh6(self):
    a = random.randint(5, 8)
    b = random.randint(2, 4)
    c = random.randint(3, 6)
    cv_hcn = 2 * (a + b)
    dt_hcn = a * b
    cv_ht = 4 * c

    noidungcauhoi = (
        'Bằng thước thẳng và ê ke, hãy thực hiện các yêu cầu sau:\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trình bày chi tiết $4$ bước vẽ hình chữ nhật $ABCD$ có cạnh $AB = %s\\text{ cm}$, $AD = %s\\text{ cm}$.\n'
        '\\item Trình bày chi tiết $4$ bước vẽ hình thoi $MNPQ$ có cạnh bằng $%s\\text{ cm}$.\n'
        '\\item Tính chu vi, diện tích của hình chữ nhật $ABCD$ và chu vi của hình thoi $MNPQ$.\n'
        '\\end{enumEX}' % (a, b, c)
    )

    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Các bước vẽ hình chữ nhật $ABCD$ ($AB = %s\\text{ cm}, AD = %s\\text{ cm}$):\\\\\n'
        '- \\textit{Bước 1:} Dùng thước thẳng vẽ đoạn thẳng $AB = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Bước 2:} Dùng ê ke vẽ đường thẳng vuông góc với $AB$ tại $A$. Trên đường thẳng đó lấy điểm $D$ sao cho $AD = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Bước 3:} Dùng ê ke vẽ đường thẳng vuông góc với $AB$ tại $B$. Trên đường thẳng đó (cùng phía với $D$) lấy điểm $C$ sao cho $BC = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Bước 4:} Dùng thước thẳng nối $D$ với $C$ ta được hình chữ nhật $ABCD$.\n'
        '\\item Các bước vẽ hình thoi $MNPQ$ cạnh $%s\\text{ cm}$:\\\\\n'
        '- \\textit{Bước 1:} Vẽ đoạn thẳng $MN = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Bước 2:} Vẽ đường thẳng đi qua $N$ (không trùng với $MN$), trên đường thẳng đó lấy điểm $P$ sao cho $NP = %s\\text{ cm}$.\\\\\n'
        '- \\textit{Bước 3:} Dùng thước và ê ke vẽ đường thẳng đi qua $P$ song song với $MN$, và đường thẳng đi qua $M$ song song với $NP$.\\\\\n'
        '- \\textit{Bước 4:} Hai đường thẳng này cắt nhau tại $Q$, ta được hình thoi $MNPQ$.\n'
        '\\item Chu vi hình chữ nhật $ABCD$ là: $2 \\cdot (%s + %s) = %s\\text{ (cm)}$.\\\\\n'
        'Diện tích hình chữ nhật $ABCD$ là: $%s \\cdot %s = %s\\text{ (cm}^2\\text{)}$.\\\\\n'
        'Chu vi hình thoi $MNPQ$ là: $4 \\cdot %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}' % (a, b, a, b, b, c, c, c, a, b, cv_hcn, a, b, dt_hcn, c, cv_ht)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
