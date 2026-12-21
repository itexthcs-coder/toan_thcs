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

def bt_dang12_p3_b5_c3_ds6(self):
    pairs = [(4, 6, 12), (6, 8, 24), (4, 10, 20), (6, 9, 18), (5, 6, 30)]
    a, b, lcm_v = random.choice(pairs)
    mult = random.randint(3, 7)
    k = lcm_v * mult + random.randint(2, lcm_v - 2)
    # Multiples of lcm_v in [-k, k] -> -mult*lcm_v .. mult*lcm_v -> 2*mult + 1 elements
    ans = 2 * mult + 1
    noidungcauhoi = "Có tất cả bao nhiêu số nguyên $x$ thỏa mãn $-%s \\le x \\le %s$ sao cho $x$ vừa chia hết cho $%s$ vừa chia hết cho $-%s$?" % (k, k, a, b)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Để $x$ chia hết cho cả $%s$ và $-%s$ thì $x$ phải là bội chung của $%s$ và $%s$, tức là $x \\;\\vdots\\; %s$.\\\\"
        "Trong đoạn từ $-%s$ đến $%s$, các bội của $%s$ là: $-%s; \\dots; 0; \\dots; %s$.\\\\"
        "Tổng số phần tử thỏa mãn là $%s + 1 + %s = %s$."
        % (a, b, a, b, lcm_v, k, k, lcm_v, mult * lcm_v, mult * lcm_v, mult, mult, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
