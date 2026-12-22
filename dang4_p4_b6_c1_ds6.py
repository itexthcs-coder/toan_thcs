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

def bt_dang4_p4_b6_c1_ds6(self):
    pairs = [
        (2, 7), (2, 8), (2, 9), (2, 10), (2, 11),
        (3, 4), (3, 5), (3, 6), (3, 7),
        (4, 4), (4, 5),
        (5, 3), (5, 4), (5, 5),
        (6, 3), (6, 4),
        (7, 3), (7, 4)
    ]
    base, e0 = random.choice(pairs)
    v0 = base ** e0
    e_down = e0 - 1
    v_down = v0 // base
    e_up1 = e0 + 1
    v_up1 = v0 * base
    e_up2 = e0 + 2
    v_up2 = v_up1 * base
    noidungcauhoi = (
        """Biết rằng $%s^{%s} = %s$. Không tính trực tiếp tích tất cả các thừa số từ đầu, hãy tính:
\\begin{enumEX}[a)]{1}
\\item Giá trị của $%s^{%s}$ và $%s^{%s}$;
\\item Giá trị của $%s^{%s}$ và hiệu $%s^{%s} - %s^{%s}$.
\\end{enumEX}"""
        % (base, e0, fmt_int_space(v0), base, e_down, base, e_up1, base, e_up2, base, e_up2, base, e_up1)
    )

    loigiai = (
        """\\begin{enumEX}[a)]{1}
\\item Ta có:\\\\
$%s^{%s} = %s^{%s} : %s = %s : %s = %s$;\\\\
$%s^{%s} = %s^{%s} \\cdot %s = %s \\cdot %s = %s$.
\\item Ta có $%s^{%s} = %s^{%s} \\cdot %s = %s \\cdot %s = %s$.\\\\
Hiệu cần tính là: $%s^{%s} - %s^{%s} = %s - %s = %s$.
\\end{enumEX}"""
        % (
            base, e_down, base, e0, base, fmt_int_space(v0), base, fmt_int_space(v_down),
            base, e_up1, base, e0, base, fmt_int_space(v0), base, fmt_int_space(v_up1),
            base, e_up2, base, e_up1, base, fmt_int_space(v_up1), base, fmt_int_space(v_up2),
            base, e_up2, base, e_up1, fmt_int_space(v_up2), fmt_int_space(v_up1), fmt_int_space(v_up2 - v_up1),
        )
    )

    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + "\n\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n"
    )
    return content
