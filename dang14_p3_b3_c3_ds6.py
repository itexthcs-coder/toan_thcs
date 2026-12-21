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

def bt_dang14_p3_b3_c3_ds6(self):
    a = random.randint(30, 80)
    b = random.randint(15, 45)
    c = random.randint(-30, 30)
    d = random.randint(20, 60)
    e = random.randint(10, 40)
    f = random.randint(-25, 35)
    # a - (x + b) = c => x = a - b - c
    # d + (e - y) = f => y = d + e - f
    x_val = a - b - c
    y_val = d + e - f
    ans = x_val + y_val
    noidungcauhoi = "Cho hai số nguyên $x, y$ thỏa mãn $%s - (x + %s) = %s$ và $%s + (%s - y) = %s$. Tính tổng $x + y$." % (a, b, c, d, e, f)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Từ đẳng thức thứ nhất: $%s - x - %s = %s \\Rightarrow %s - x = %s \\Rightarrow x = %s$.\\\\"
        "Từ đẳng thức thứ hai: $%s + %s - y = %s \\Rightarrow %s - y = %s \\Rightarrow y = %s$.\\\\"
        "Vậy $x + y = %s + %s = %s$."
        % (a, b, c, a - b, c, x_val,
           d, e, f, d + e, f, y_val,
           fmt_p(x_val), fmt_p(y_val), ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
