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

def bt_dang8_p4_b2_c3_ds6(self):
    a_abs = random.randint(18, 45)
    a = -a_abs
    b = random.randint(12, 38)
    while b == a_abs:
        b = random.randint(12, 38)
    ab_diff = a - b
    ba_diff = b - a
    p = random.randint(5, 15)

    noidungcauhoi = (
        "Cho hai số nguyên $a = %s$ và $b = %s$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Tính các hiệu $a - b$, $b - a$ và nêu nhận xét về mối quan hệ giữa hai kết quả đó. Tính tổng $(a - b) + (b - a)$.\n"
        "\\item Có bạn khẳng định rằng: ``Tổng của hai số nguyên khác dấu luôn là một số nguyên âm''. Theo em, khẳng định đó đúng hay sai? Hãy giải thích và lấy $3$ ví dụ minh họa cho các trường hợp có thể xảy ra.\n"
        "\\end{enumEX}"
        % (a, b)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Ta có:\\\\"
        "$a - b = %s - %s = %s + (-%s) = %s$;\\\\"
        "$b - a = %s - (%s) = %s + %s = %s$.\\\\"
        "Nhận xét: Hai kết quả $%s$ và $%s$ là hai số nguyên đối nhau.\\\\"
        "Do đó, tổng $(a - b) + (b - a) = (%s) + %s = 0$.\n"
        "\\item Khẳng định trên là \\textbf{sai}. Tổng của hai số nguyên khác dấu có thể là số nguyên dương, số nguyên âm hoặc bằng $0$, tùy thuộc vào phần số tự nhiên của hai số hạng:\\\\"
        "- Nếu số dương có phần số tự nhiên lớn hơn thì tổng là số dương, ví dụ: $%s + (-%s) = %s > 0$.\\\\"
        "- Nếu số âm có phần số tự nhiên lớn hơn thì tổng là số âm, ví dụ: $(-%s) + %s = %s < 0$.\\\\"
        "- Nếu hai số đối nhau (phần số tự nhiên bằng nhau) thì tổng bằng $0$, ví dụ: $%s + (-%s) = 0$.\n"
        "\\end{enumEX}"
        % (a, b, a, b, ab_diff,
           b, a, b, a_abs, ba_diff,
           ab_diff, ba_diff, ab_diff, ba_diff,
           p + 4, p, 4,
           p + 6, p, -6,
           p, p)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
