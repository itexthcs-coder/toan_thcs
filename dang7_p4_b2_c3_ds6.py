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

def bt_dang7_p4_b2_c3_ds6(self):
    # (a): (-a*) + (-b*) = -c  (with units unique or given one digit, let's do two distinct solvable digit puzzles)
    # Puzzle a: (-a_ten*) + (-b) = -c
    a_ten = random.randint(3, 7)
    star1 = random.randint(1, 9)
    b1 = random.randint(15, 48)
    c1 = (a_ten * 10 + star1) + b1

    # Puzzle b: (-x**) + y** -> let's use exact structure of BT 3.18b: (-789) + \overline{2**} = -515
    # Choose M in [600, 899], N = n_hun*100 + s2*10 + s3, with M > N so (-M) + N = -(M - N)
    m_num = random.randint(620, 895)
    n_hun = random.randint(1, 4)
    s2 = random.randint(1, 9)
    s3 = random.randint(1, 9)
    n_num = n_hun * 100 + s2 * 10 + s3
    res2 = -(m_num - n_num)

    noidungcauhoi = (
        "Hãy tìm các chữ số thích hợp thay cho mỗi dấu ``$*$'' để được phép tính đúng (nêu rõ cách lập luận):\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item $(-\\overline{%s*}) + (-%s) = -%s$;\n"
        "\\item $(-%s) + \\overline{%s**} = %s$.\n"
        "\\end{enumEX}"
        % (a_ten, b1, c1, m_num, n_hun, res2)
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Theo quy tắc cộng hai số nguyên âm, ta có:\\\\"
        "$-(\\overline{%s*} + %s) = -%s \\Rightarrow \\overline{%s*} + %s = %s$.\\\\"
        "Suy ra $\\overline{%s*} = %s - %s = %s$. Vậy chữ số cần thay vào dấu ``$*$'' là $%s$.\n"
        "\\item Theo quy tắc cộng hai số nguyên khác dấu, vì tổng bằng $%s < 0$ và $%s > \\overline{%s**}$, ta có:\\\\"
        "$-(%s - \\overline{%s**}) = %s \\Rightarrow %s - \\overline{%s**} = %s$.\\\\"
        "Suy ra $\\overline{%s**} = %s - %s = %s$.\\\\"
        "Đối chiếu từng hàng chục và hàng đơn vị, hai dấu ``$*$'' lần lượt từ trái sang phải là chữ số $%s$ và chữ số $%s$.\n"
        "\\end{enumEX}"
        % (a_ten, b1, c1, a_ten, b1, c1,
           a_ten, c1, b1, a_ten * 10 + star1, star1,
           res2, m_num, n_hun,
           m_num, n_hun, res2, m_num, n_hun, -res2,
           n_hun, m_num, -res2, n_num,
           s2, s3)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
