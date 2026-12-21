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

def bt_dang8_p4_b6_c1_ds6(self):
    mode = random.choice(["base2", "base3"])
    if mode == "base2":
        # C = 2 + 2^2 + 2^3 + 2^4 + 2^5 + 2^6 -> div by 3 (group 2) and div by 7 (group 3)
        noidungcauhoi = (
            """Cho tổng $C = 2 + 2^2 + 2^3 + 2^4 + 2^5 + 2^6$. Bằng cách nhóm các số hạng và đặt thừa số chung, hãy chứng minh:
\\begin{enumEX}[a)]{1}
\\item Tổng $C$ chia hết cho $3$;
\\item Tổng $C$ chia hết cho $7$.
\\end{enumEX}"""
        )
        loigiai = (
            """\\begin{enumEX}[a)]{1}
\\item Nhóm hai số hạng liên tiếp thành từng cặp:\\\\
$C = (2 + 2^2) + (2^3 + 2^4) + (2^5 + 2^6) = 2(1 + 2) + 2^3(1 + 2) + 2^5(1 + 2)$\\\\
$= 2 \\cdot 3 + 2^3 \\cdot 3 + 2^5 \\cdot 3 = 3 \\cdot (2 + 2^3 + 2^5) \\vdots 3$.
\\item Nhóm ba số hạng liên tiếp thành từng nhóm:\\\\
$C = (2 + 2^2 + 2^3) + (2^4 + 2^5 + 2^6) = 2(1 + 2 + 2^2) + 2^4(1 + 2 + 2^2)$\\\\
$= 2 \\cdot 7 + 2^4 \\cdot 7 = 7 \\cdot (2 + 2^4) \\vdots 7$.
\\end{enumEX}"""
        )
    else:
        # C = 3 + 3^2 + 3^3 + 3^4 + 3^5 + 3^6 -> div by 4 (group 2) and div by 13 (group 3)
        noidungcauhoi = (
            """Cho tổng $C = 3 + 3^2 + 3^3 + 3^4 + 3^5 + 3^6$. Bằng cách nhóm các số hạng và đặt thừa số chung, hãy chứng minh:
\\begin{enumEX}[a)]{1}
\\item Tổng $C$ chia hết cho $4$;
\\item Tổng $C$ chia hết cho $13$.
\\end{enumEX}"""
        )
        loigiai = (
            """\\begin{enumEX}[a)]{1}
\\item Nhóm hai số hạng liên tiếp thành từng cặp:\\\\
$C = (3 + 3^2) + (3^3 + 3^4) + (3^5 + 3^6) = 3(1 + 3) + 3^3(1 + 3) + 3^5(1 + 3)$\\\\
$= 3 \\cdot 4 + 3^3 \\cdot 4 + 3^5 \\cdot 4 = 4 \\cdot (3 + 3^3 + 3^5) \\vdots 4$.
\\item Nhóm ba số hạng liên tiếp thành từng nhóm:\\\\
$C = (3 + 3^2 + 3^3) + (3^4 + 3^5 + 3^6) = 3(1 + 3 + 3^2) + 3^4(1 + 3 + 3^2)$\\\\
$= 3 \\cdot 13 + 3^4 \\cdot 13 = 13 \\cdot (3 + 3^4) \\vdots 13$.
\\end{enumEX}"""
        )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
