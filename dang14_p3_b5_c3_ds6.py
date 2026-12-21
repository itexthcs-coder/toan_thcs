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

def bt_dang14_p3_b5_c3_ds6(self):
    d = random.choice([3, 4, 5, 6])
    q = random.randint(4, 15)
    c = d * q
    a = random.randint(25, 55)
    b = a + random.randint(4, 12)
    # a*(b - c) - b*(a - c) = c*(b - a) -> divided by (-d) gives -q*(b - a)
    ans = -q * (b - a)
    expr = "[%s \\cdot (%s - %s) - %s \\cdot (%s - %s)] : (-%s)" % (a, b, c, b, a, c, d)
    noidungcauhoi = "Tính hợp lí giá trị của biểu thức $D = %s$." % expr
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Áp dụng tính chất phân phối trong ngoặc vuông:\\\\"
        "$%s \\cdot (%s - %s) - %s \\cdot (%s - %s) = %s \\cdot %s - %s \\cdot %s - %s \\cdot %s + %s \\cdot %s = %s \\cdot (%s - %s) = %s \\cdot %s = %s$.\\\\"
        "Khi đó $D = %s : (-%s) = %s$."
        % (a, b, c, b, a, c, a, b, a, c, b, a, b, c, c, b, a, c, b - a, c * (b - a),
           c * (b - a), d, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
