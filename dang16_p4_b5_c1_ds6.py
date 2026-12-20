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

def bt_dang16_p4_b5_c1_ds6(self):
    popA = 1800000 + random.randint(1200, 9500)
    kem = random.randint(25000, 48000)
    popB = 2 * popA + kem
    tong_AB = popA + popB

    noidungcauhoi = (
        """Theo số liệu thống kê dân số năm $2019$, dân số của tỉnh A là $%s$ người. Biết rằng hai lần số dân tỉnh A kém số dân tỉnh B là $%s$ người.
\\begin{enumEX}[a)]{1}
\\item Tính số dân của tỉnh B.
\\item Tính tổng số dân của cả hai tỉnh A và B.
\\end{enumEX}"""
        % (fmt_int_space(popA), fmt_int_space(kem))
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Hai lần số dân của tỉnh A là: $2 \\cdot %s = %s$ (người).\\\\
Vì hai lần số dân tỉnh A kém số dân tỉnh B là $%s$ người nên số dân của tỉnh B là:\\\\
$%s + %s = %s$ (người).
\\item Tổng số dân của cả hai tỉnh A và B là:\\\\
$%s + %s = %s$ (người).
\\end{enumEX}"""
        % (
            fmt_int_space(popA), fmt_int_space(2 * popA),
            fmt_int_space(kem), fmt_int_space(2 * popA), fmt_int_space(kem), fmt_int_space(popB),
            fmt_int_space(popA), fmt_int_space(popB), fmt_int_space(tong_AB),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
