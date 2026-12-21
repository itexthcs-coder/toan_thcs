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

def bt_dang15_p3_b3_c3_ds6(self):
    x1 = random.randint(120, 280)
    x2 = random.randint(30, 90)
    x3 = random.randint(25, 75)
    x4 = random.randint(15, 65)
    # A = (x1 - x2) - (x3 - x4) = x1 - x2 - x3 + x4
    # B = x1 - (x2 + x3 + x4) = x1 - x2 - x3 - x4
    # A - B = 2 * x4
    a_val = (x1 - x2) - (x3 - x4)
    b_val = x1 - (x2 + x3 + x4)
    ans = a_val - b_val
    noidungcauhoi = "Cho hai biểu thức $A = (%s - %s) - (%s - %s)$ và $B = %s - (%s + %s + %s)$. Tính hiệu $A - B$." % (x1, x2, x3, x4, x1, x2, x3, x4)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Bỏ dấu ngoặc cả hai biểu thức:\\\\"
        "$A = %s - %s - %s + %s = %s$;\\\\"
        "$B = %s - %s - %s - %s = %s$.\\\\"
        "Suy ra $A - B = %s - (%s) = %s$ (hoặc rút gọn trực tiếp $A - B = %s + %s = %s$)."
        % (x1, x2, x3, x4, a_val,
           x1, x2, x3, x4, b_val,
           fmt_p(a_val), fmt_p(b_val), ans, x4, x4, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
