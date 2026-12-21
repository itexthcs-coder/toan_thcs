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

def bt_dang15_p3_b5_c3_ds6(self):
    g = random.choice([6, 8, 9, 12, 14, 15, 18])
    m = g * random.randint(3, 6)
    n = g * random.randint(4, 7)
    while math.gcd(m // g, n // g) != 1:
        n += g
    k1 = random.randint(10, 25)
    k2 = m - k1
    # Expr 1: k1 + k2 = m; Expr 2: -(k3 * p + r) = -n
    p_f = random.choice([2, 3, 4])
    k3 = random.randint(4, 10)
    r_f = n - k3 * p_f
    ans = -g
    noidungcauhoi = "Tìm ước chung nguyên nhỏ nhất của hai số $A = %s + %s$ và $B = -(%s \\cdot %s + %s)$." % (k1, k2, k3, p_f, fmt_p(r_f))
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Ta tính $A = %s$ và $B = -%s$.\\\\"
        "Ước chung lớn nhất của $|A| = %s$ và $|B| = %s$ là $%s$.\\\\"
        "Vì số đối của ước chung dương lớn nhất là ước chung nhỏ nhất, nên ước chung nhỏ nhất của $A$ và $B$ là $-%s$."
        % (m, n, m, n, g, g)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
