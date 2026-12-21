# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 11:45:00 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from collections import Counter
from random import sample

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def bt_dang10_p3_b3_c3_ds6(self):
    s = random.choice([-4, -3, -2, 2, 3, 4])
    k = random.choice([1, 2])
    # Base centered at s: [3k+s, -2k+s, -k+s; -4k+s, s, 4k+s; k+s, 2k+s, -3k+s]
    a_val = 3 * k + s
    top_m = -2 * k + s
    top_r = -k + s
    mid_l = -4 * k + s
    b_val = s
    c_val = 4 * k + s
    d_val = k + s
    e_val = 2 * k + s
    g_val = -3 * k + s
    row_sum = 3 * s
    ans = a_val + e_val - g_val

    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|}\n"
        "\\hline\n"
        "$a$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "$%s$ & $%s$ & $c$ \\\\\n"
        "\\hline\n"
        "$d$ & $e$ & $g$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        % (top_m, top_r, mid_l, b_val)
    )
    noidungcauhoi = (
        "Cho bảng vuông $3 \\times 3$ sau biết tổng các số ở mỗi hàng, mỗi cột và mỗi đường chéo đều bằng $%s$:\n"
        % row_sum + tbl +
        "Tìm các số nguyên $a, c, d, e, g$ và tính giá trị biểu thức $a + e - g$."
    )
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Dựa vào tổng mỗi hàng, cột, đường chéo bằng $%s$:\\\\"
        "- Hàng $1$: $a + %s + %s = %s \\Rightarrow a = %s$.\\\\"
        "- Đường chéo chính: $%s + %s + g = %s \\Rightarrow g = %s$.\\\\"
        "- Cột $1$: $%s + %s + d = %s \\Rightarrow d = %s$.\\\\"
        "- Hàng $3$: $%s + e + %s = %s \\Rightarrow e = %s$.\\\\"
        "Vậy $a + e - g = %s + %s - %s = %s$."
        % (row_sum,
           fmt_p(top_m), fmt_p(top_r), row_sum, a_val,
           fmt_p(a_val), fmt_p(b_val), row_sum, g_val,
           fmt_p(a_val), fmt_p(mid_l), row_sum, d_val,
           fmt_p(d_val), fmt_p(g_val), row_sum, e_val,
           fmt_p(a_val), fmt_p(e_val), fmt_p(g_val), ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
