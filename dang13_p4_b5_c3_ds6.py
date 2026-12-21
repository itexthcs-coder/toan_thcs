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

def bt_dang13_p4_b5_c3_ds6(self):
    n = random.choice([15, 25])
    grps = n // 5
    noidungcauhoi = (
        "Cho $%s$ số nguyên thỏa mãn tính chất: tích của $5$ số bất kì trong chúng đều là số nguyên âm.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Giải thích vì sao trong $%s$ số đã cho không thể có số $0$ và không thể có từ $5$ số nguyên dương trở lên.\n"
        "\\item Chứng minh rằng tích của tất cả $%s$ số đã cho mang dấu âm. Nếu đổi dấu tất cả $%s$ số đó thì tích mới mang dấu gì?\n"
        "\\end{enumEX}"
        % (n, n, n, n)
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Lập luận phản chứng:\\\\"
        "- Nếu trong $%s$ số có ít nhất một số $0$, ta chọn $5$ số gồm số $0$ đó và $4$ số khác thì tích của $5$ số này bằng $0$ (không phải số âm), trái giả thiết.\\\\"
        "- Nếu trong $%s$ số có từ $5$ số dương trở lên, ta chọn $5$ số dương đó thì tích của chúng là số dương, cũng trái giả thiết.\n"
        "\\item Chia $%s$ số đã cho thành $%s$ nhóm rời nhau, mỗi nhóm gồm $5$ số.\\\\"
        "Theo giả thiết, tích của mỗi nhóm $5$ số đều là số nguyên âm. Do đó tích của cả $%s$ số chính là tích của $%s$ số âm ($%s$ là số lẻ), nên tích của $%s$ số đã cho mang dấu âm.\\\\"
        "Khi đổi dấu tất cả $%s$ số ($%s$ là số lẻ thừa số), tích mới sẽ đổi dấu từ âm thành dương."
        "\n\\end{enumEX}"
        % (n, n, n, grps, n, grps, grps, n, n, n)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
