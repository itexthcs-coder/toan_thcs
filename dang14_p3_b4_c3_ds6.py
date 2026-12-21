# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 13:10:00 2024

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

def bt_dang14_p3_b4_c3_ds6(self):
    start = random.choice([-5, -4, -6])
    if start == -5:
        # (-5)*(-4)*(-3)*(-2) = 120
        p1 = 120
        expr1 = "(-5) \\cdot (-4) \\cdot (-3) \\cdot (-2)"
    elif start == -4:
        # (-4)*(-3)*(-2)*(-1) = 24
        p1 = 24
        expr1 = "(-4) \\cdot (-3) \\cdot (-2) \\cdot (-1)"
    else:
        # (-6)*(-5)*(-4)*(-3) = 360
        p1 = 360
        expr1 = "(-6) \\cdot (-5) \\cdot (-4) \\cdot (-3)"
    a = random.randint(12, 35)
    b = random.randint(5, 14)
    ans = p1 + a * (-b)
    noidungcauhoi = "Tính giá trị của biểu thức $P = %s + %s \\cdot (-%s)$." % (expr1, a, b)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Ta tính từng tích:\\\\"
        "$%s = %s$ (vì có $4$ thừa số âm nên tích dương), và $%s \\cdot (-%s) = %s$.\\\\"
        "Vậy $P = %s + (%s) = %s$."
        % (expr1, p1, a, b, -a * b, p1, -a * b, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
