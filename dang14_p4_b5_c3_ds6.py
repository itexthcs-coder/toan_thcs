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

def bt_dang14_p4_b5_c3_ds6(self):
    k = random.choice([3, 4, 5])
    a1, b1 = 2 * k, -k
    a2, b2 = -3 * k, -k
    noidungcauhoi = (
        "Xét hai số nguyên $a$ và $b$ đều là bội của $%s$. Có hay không hai số $a$ và $b$ như vậy mà hiệu $a - b$:\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Lớn hơn cả $a$ và $b$? Hãy nêu điều kiện và lấy một ví dụ minh họa bằng số cụ thể.\n"
        "\\item Lớn hơn $a$ nhưng nhỏ hơn $b$? Hãy nêu điều kiện và lấy một ví dụ minh họa bằng số cụ thể.\n"
        "\\end{enumEX}"
        % k
    )
    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item \\textbf{Có.} Để $a - b > a$ thì phải có $b < 0$, và để $a - b > b$ thì $a > b + b$.\\\\"
        "Ví dụ chọn $a = %s$ và $b = %s$ (đều là bội của $%s$): khi đó $a - b = %s - (%s) = %s$. Rõ ràng $%s > %s$ và $%s > %s$.\n"
        "\\item \\textbf{Có.} Để $a - b > a$ thì vẫn cần $b < 0$, và để $a - b < b$ thì $a < b + b$ (khi đó $a$ cũng âm và nhỏ hơn $b$).\\\\"
        "Ví dụ chọn $a = %s$ và $b = %s$ (đều là bội của $%s$): khi đó $a - b = (%s) - (%s) = %s$. Rõ ràng $%s < %s < %s$."
        "\n\\end{enumEX}"
        % (a1, b1, k, a1, b1, a1 - b1, a1 - b1, a1, a1 - b1, b1,
           a2, b2, k, a2, b2, a2 - b2, a2, a2 - b2, b2)
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
