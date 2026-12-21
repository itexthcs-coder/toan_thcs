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

def bt_dang9_p3_b5_c3_ds6(self):
    p = random.choice([3, 5, 7])
    b = random.randint(2, 6)
    a = 2 * b + p
    # 2x + a = 2(x + b) + p => p : (x + b) => min x + b = -p => min x = -p - b
    ans = -p - b
    noidungcauhoi = "Tìm số nguyên $x$ nhỏ nhất thỏa mãn $(2x + %s) \\;\\vdots\\; (x + %s)$." % (a, b)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Ta tách $2x + %s = 2 \\cdot (x + %s) + %s$.\\\\"
        "Vì $2 \\cdot (x + %s) \\;\\vdots\\; (x + %s)$, nên để $(2x + %s) \\;\\vdots\\; (x + %s)$ thì $%s \\;\\vdots\\; (x + %s)$.\\\\"
        "Ước nhỏ nhất của $%s$ là $-%s$, khi đó $x + %s = -%s \\Rightarrow x = %s$."
        % (a, b, p, b, b, a, b, p, b, p, p, b, p, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
