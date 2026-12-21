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

def bt_dang8_p3_b3_c3_ds6(self):
    a = random.randint(80, 190)
    b = random.randint(40, 110)
    c = random.randint(15, 65)
    d = random.randint(-50, 80)
    # a - b + x + c = d => x = d - (a - b + c)
    k = a - b + c
    ans = d - k
    noidungcauhoi = "Tìm số nguyên $x$ thỏa mãn $%s - [%s - (x + %s)] = %s$." % (a, b, c, d)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Bỏ dấu ngoặc tròn rồi bỏ dấu ngoặc vuông ở vế trái:\\\\"
        "$%s - [%s - x - %s] = %s \\Rightarrow %s - %s + x + %s = %s$.\\\\"
        "Thu gọn phần số: $(%s - %s + %s) + x = %s \\Rightarrow %s + x = %s$.\\\\"
        "Suy ra $x = %s - %s = %s$."
        % (a, b, c, d, a, b, c, d,
           a, b, c, d, k, d,
           d, fmt_p(k), ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
