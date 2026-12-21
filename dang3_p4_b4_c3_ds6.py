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

def bt_dang3_p4_b4_c3_ds6(self):
    a = random.randint(2, 5)
    b = random.randint(3, 6)
    c = random.randint(4, 7)
    d = random.randint(2, 5)
    p_val = a * (-b) * c * (-d)

    noidungcauhoi = (
        "Cho tích $P = %s \\cdot (-%s) \\cdot %s \\cdot (-%s)$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hãy tính giá trị của tích $P$ và giải thích dấu của $P$ dựa vào số lượng thừa số âm.\n"
        "\\item Tích $P$ sẽ có giá trị bằng bao nhiêu nếu ta đổi dấu tất cả $4$ thừa số? Nếu ta chỉ đổi dấu $3$ thừa số bất kì thì kết quả mới bằng bao nhiêu?\n"
        "\\end{enumEX}"
        % (a, b, c, d)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Nhóm các thừa số:\\\\"
        "$P = [%s \\cdot (-%s)] \\cdot [%s \\cdot (-%s)] = (%s) \\cdot (%s) = %s$.\\\\"
        "Vì trong tích $P$ có $2$ thừa số âm ($2$ là số chẵn) và $2$ thừa số dương nên $P$ mang dấu dương ($%s > 0$).\n"
        "\\item Xét sự thay đổi khi đổi dấu các thừa số:\\\\"
        "- Nếu đổi dấu tất cả $4$ thừa số, ta được tích mới $(-%s) \\cdot %s \\cdot (-%s) \\cdot %s$, vẫn có đúng $2$ thừa số âm (số chẵn) nên tích không đổi và vẫn bằng $%s$.\\\\"
        "- Nếu chỉ đổi dấu $3$ thừa số bất kì (số lẻ lần đổi dấu), tích sẽ đổi dấu thành số đối của $P$, tức là bằng $-%s$."
        "\n\\end{enumEX}"
        % (a, b, c, d, -a * b, -c * d, p_val, p_val,
           a, b, c, d, p_val, p_val)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
