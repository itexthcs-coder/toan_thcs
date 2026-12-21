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

def bt_dang1_p4_b4_c3_ds6(self):
    a = random.randint(8, 18)
    k = random.choice([4, 5])
    p1 = (-a) * k
    m = random.randint(12, 25)
    n = random.randint(4, 9)
    p = random.randint(6, 14)
    q = random.randint(5, 12)
    p2 = (-m) * n
    p3 = p * (-q)
    if p2 == p3:
        q += 1
        p3 = p * (-q)

    sum_terms = " + ".join("(-%s)" % a for _ in range(k))
    noidungcauhoi = (
        "Xét bài toán về phép nhân hai số nguyên khác dấu:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy viết tổng $S = %s$ ($%s$ số hạng) dưới dạng tích của hai số nguyên và tính kết quả, rồi kiểm tra lại bằng quy tắc nhân hai số nguyên khác dấu.\n"
        "\\item Áp dụng quy tắc nhân hai số nguyên khác dấu để tính $A = (-%s) \\cdot %s$ và $B = %s \\cdot (-%s)$, sau đó so sánh $A$ và $B$.\n"
        "\\end{enumEX}"
        % (sum_terms, k, m, n, p, q)
    )

    cmp_ab = "$A > B$" if p2 > p3 else "$A < B$"
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Vì $S$ gồm $%s$ số hạng bằng nhau là $(-%s)$ cộng lại, nên:\\\\"
        "$S = (-%s) \\cdot %s$.\\\\"
        "Tính theo phép cộng: $S = %s$.\\\\"
        "Tính theo quy tắc nhân hai số nguyên khác dấu: $(-%s) \\cdot %s = -(%s \\cdot %s) = %s$. Hai kết quả khớp nhau.\n"
        "\\item Ta có:\\\\"
        "$A = (-%s) \\cdot %s = -(%s \\cdot %s) = %s$;\\\\"
        "$B = %s \\cdot (-%s) = -(%s \\cdot %s) = %s$.\\\\"
        "Vì $%s %s %s$ nên %s."
        "\n\\end{enumEX}"
        % (k, a, a, k, p1, a, k, a, k, p1,
           m, n, m, n, p2,
           p, q, p, q, p3,
           p2, (">" if p2 > p3 else "<"), p3, cmp_ab)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
