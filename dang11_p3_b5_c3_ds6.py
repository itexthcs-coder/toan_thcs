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

def bt_dang11_p3_b5_c3_ds6(self):
    x_val = random.choice([-5, -4, -3, 3, 4, 5])
    y_val = random.choice([-6, -4, -3, 3, 4, 6])
    d1 = random.randint(4, 9)
    d2 = random.randint(3, 8)
    m1 = x_val * d1
    m2 = y_val * (-d2)
    # x = m1 : d1, y = m2 : (-d2)
    ans = 5 * x_val * y_val - 3 * (x_val + y_val)
    noidungcauhoi = "Cho $x = %s : %s$ và $y = %s : (-%s)$. Tính giá trị của biểu thức $A = 5xy - 3(x + y)$." % (fmt_p(m1), d1, fmt_p(m2), d2)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Ta có $x = %s : %s = %s$ và $y = %s : (-%s) = %s$.\\\\"
        "Thay vào $A$: $A = 5 \\cdot %s \\cdot %s - 3 \\cdot (%s + %s) = %s - %s = %s$."
        % (fmt_p(m1), d1, x_val, fmt_p(m2), d2, y_val,
           fmt_p(x_val), fmt_p(y_val), fmt_p(x_val), fmt_p(y_val),
           5 * x_val * y_val, 3 * (x_val + y_val), ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
