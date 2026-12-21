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

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang15_p4_b5_c3_ds6(self):
    m = random.choice([5, 6])
    factors = " \\cdot ".join("(-%s)" % i for i in range(1, m + 1))
    p_val = 1
    for i in range(1, m + 1):
        p_val *= (-i)
    noidungcauhoi = (
        "Cho tích $P = %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Xác định dấu và tính giá trị của tích $P$.\n"
        "\\item Dấu và giá trị của $P$ thay đổi thế nào nếu đổi dấu $3$ thừa số bất kì của nó? Nếu đổi dấu toàn bộ $%s$ thừa số của $P$ thì sao?\n"
        "\\end{enumEX}"
        % (factors, m)
    )
    sign_p = "dấu âm ($P < 0$)" if p_val < 0 else "dấu dương ($P > 0$)"
    opp_sign = "dấu dương" if p_val < 0 else "dấu âm"
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tích $P$ gồm $%s$ thừa số nguyên âm, nên $P$ mang %s.\\\\"
        "Giá trị của $P$: $P = %s = %s$.\n"
        "\\item Xét khi đổi dấu các thừa số:\\\\"
        "- Khi đổi dấu $3$ thừa số bất kì ($3$ là số lẻ), tích đổi dấu $3$ lần nên $P$ đổi sang %s và có giá trị là $%s$.\\\\"
        "- Khi đổi dấu toàn bộ $%s$ thừa số: vì $%s$ là số %s nên tích mới %s và có giá trị bằng $%s$."
        "\n\\end{enumEX}"
        % (m, sign_p, factors, p_val,
           opp_sign, -p_val,
           m, m, ("lẻ" if m % 2 == 1 else "chẵn"),
           ("đổi dấu" if m % 2 == 1 else "không đổi dấu"),
           (-p_val if m % 2 == 1 else p_val))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
