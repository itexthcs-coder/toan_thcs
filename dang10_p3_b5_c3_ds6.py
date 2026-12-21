# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 14:45:00 2024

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

def bt_dang10_p3_b5_c3_ds6(self):
    q = random.choice([-6, -5, -4, -3, 3, 4, 5, 6])
    d = random.randint(4, 12)
    c_abs = abs(q * d)
    # rhs = (-c_abs) : d (if q < 0) or (-c_abs) : (-d) (if q > 0)
    if q < 0:
        rhs_str = "(-%s) : %s" % (c_abs, d)
    else:
        rhs_str = "(-%s) : (-%s)" % (c_abs, d)
    diff_xb = random.choice([-8, -5, -4, -3, 3, 4, 5, 8])
    a = -(q * diff_xb)
    b = random.randint(5, 16)
    x_sol = b + diff_xb
    # Form: a_expr : (x - b) = rhs_str
    noidungcauhoi = "Tìm số nguyên $x$ thỏa mãn $%s : (x - %s) = %s$." % (fmt_p(a), b, rhs_str)
    dapan = '\\shortans[0]{$%s$}\n' % x_sol
    loigiai = (
        "Tính vế phải: $%s = %s$.\\\\"
        "Khi đó $%s : (x - %s) = %s \\Rightarrow x - %s = %s : %s = %s$.\\\\"
        "Suy ra $x = %s + %s = %s$."
        % (rhs_str, q, fmt_p(a), b, q, b, fmt_p(a), fmt_p(q), diff_xb, diff_xb, b, x_sol)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
