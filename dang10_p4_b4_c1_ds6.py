# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def fmt_int_space(n):
    s = str(n)
    res = []
    while len(s) > 3:
        res.append(s[-3:])
        s = s[:-3]
    res.append(s)
    return '\\,'.join(reversed(res))

def bt_dang10_p4_b4_c1_ds6(self):
    # a) 4x3 + 25y = S (x in 1..4, y in 1..5 -> no carry)
    dx = random.randint(1, 4)
    dy = random.randint(1, 5)
    n1 = 400 + dx * 10 + 3
    n2 = 250 + dy
    S = n1 + n2

    # b) 7a2 - 23b = H (b in 4..9 -> borrow 1; a in 5..9 -> a-1-3 >= 1)
    da = random.randint(5, 9)
    db = random.randint(4, 9)
    m1 = 700 + da * 10 + 2
    m2 = 230 + db
    H = m1 - m2

    noidungcauhoi = (
        """Tìm các chữ số thích hợp thay cho các chữ cái trong mỗi phép tính sau:
\\begin{enumEX}[a)]{1}
\\item $\\overline{4x3} + \\overline{25y} = %s$;
\\item $\\overline{7a2} - \\overline{23b} = %s$.
\\end{enumEX}"""
        % (S, H)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Xét hàng đơn vị: $3 + y$ có chữ số tận cùng là $%s$, vì $0 \\le y \\le 9$ nên $3 + y = %s \\Rightarrow y = %s$ (không nhớ).\\\\
Xét hàng chục: $x + 5 = %s \\Rightarrow x = %s$.\\\\
Thử lại: $%s + %s = %s$ (đúng). Vậy $x = %s, y = %s$.
\\item Xét hàng đơn vị: vì $2$ trừ $b$ được tận cùng là $%s > 2$ nên phép trừ có nhớ $1$: $12 - b = %s \\Rightarrow b = %s$ (nhớ $1$ sang hàng chục).\\\\
Xét hàng chục: $a - (3 + 1) = %s \\Rightarrow a - 4 = %s \\Rightarrow a = %s$.\\\\
Thử lại: $%s - %s = %s$ (đúng). Vậy $a = %s, b = %s$.
\\end{enumEX}"""
        % (
            3 + dy, 3 + dy, dy, dx + 5, dx, n1, n2, S, dx, dy,
            12 - db, 12 - db, db, da - 4, da - 4, da, m1, m2, H, da, db,
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
