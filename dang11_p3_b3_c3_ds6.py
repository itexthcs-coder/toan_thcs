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

def bt_dang11_p3_b3_c3_ds6(self):
    m = random.randint(18, 35)
    n = m + random.randint(2, 5)
    p = random.randint(15, 30)
    q = p + random.randint(1, 4)
    sum_s = sum(range(-m, n + 1))
    sum_t = sum(range(-p + 1, q))
    ans = sum_s - sum_t
    noidungcauhoi = "Gọi $A$ là tổng tất cả các số nguyên thuộc tập hợp $S = \\{x \\in \\mathbb{Z} \\mid -%s \\le x \\le %s\\}$ và $B$ là tổng tất cả các số nguyên thuộc tập hợp $T = \\{x \\in \\mathbb{Z} \\mid -%s < x < %s\\}$. Tính hiệu $A - B$." % (m, n, p, q)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Ghép các cặp số đối nhau trong mỗi tập hợp:\\\\"
        "- Trong $S$, các số từ $-%s$ đến $%s$ có tổng bằng $0$, phần còn lại cho $A = %s$.\\\\"
        "- Trong $T$, các số từ $-%s$ đến $%s$ có tổng bằng $0$, phần còn lại cho $B = %s$.\\\\"
        "Vậy $A - B = %s - %s = %s$."
        % (m, m, sum_s, p - 1, p - 1, sum_t, sum_s, fmt_p(sum_t), ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
