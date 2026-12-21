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

def bt_dang19_p4_b4_c3_ds6(self):
    t0 = Decimal(random.choice(['12.5', '14.2', '15.8', '16.4']))
    r = Decimal(random.choice(['5.5', '6.2', '6.5']))
    h = random.choice([2, 3])
    delta = (Decimal(h) * (-r)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    t_peak = (t0 + delta).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    t_other = -Decimal(random.choice(['4.5', '5.8', '6.4']))
    diff_other = (t0 - t_other).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

    noidungcauhoi = (
        "Ở chân một ngọn núi, nhiệt độ đo được là $%s^\\circ\\text{C}$. Theo quy luật khí hậu, cứ lên cao $1\\text{ km}$ thì nhiệt độ thay đổi $-%s^\\circ\\text{C}$.\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Hỏi khi lên tới đỉnh núi ở độ cao $%s\\text{ km}$, nhiệt độ đã thay đổi bao nhiêu độ C và nhiệt độ trên đỉnh núi là bao nhiêu độ C?\n"
        "\\item Tại một trạm khí tượng vùng cực cùng lúc đó, nhiệt độ đo được là $%s^\\circ\\text{C}$. Tính độ chênh lệch nhiệt độ giữa chân núi và trạm khí tượng đó.\n"
        "\\end{enumEX}"
        % (fmt_num(t0), fmt_num(r), h, fmt_num(t_other))
    )

    loigiai = (
        "\\begin{enumEX}[a)]{1}\n"
        "\\item Khi lên cao $%s\\text{ km}$, nhiệt độ thay đổi một lượng là: $%s \\cdot (-%s) = %s^\\circ\\text{C}$.\\\\"
        "Nhiệt độ trên đỉnh núi là: $%s + (%s) = %s^\\circ\\text{C}$.\n"
        "\\item Độ chênh lệch nhiệt độ giữa chân núi ($%s^\\circ\\text{C}$) và trạm khí tượng ($%s^\\circ\\text{C}$) là:\\\\"
        "$%s - (%s) = %s + %s = %s^\\circ\\text{C}$."
        "\n\\end{enumEX}"
        % (h, h, fmt_num(r), fmt_num(delta),
           fmt_num(t0), fmt_num(delta), fmt_num(t_peak),
           fmt_num(t0), fmt_num(t_other),
           fmt_num(t0), fmt_num(t_other), fmt_num(t0), fmt_num(-t_other), fmt_num(diff_other))
    )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
