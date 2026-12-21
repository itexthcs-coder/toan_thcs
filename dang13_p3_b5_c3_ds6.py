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

def bt_dang13_p3_b5_c3_ds6(self):
    # Pick A with smallest prime factor 2 or 3 so second largest positive divisor is A/2 or A/3
    p = random.choice([2, 3])
    m = random.choice([15, 21, 25, 27, 35]) if p == 3 else random.randint(25, 75)
    a = p * m
    if p == 3 and m % 2 == 0:
        m += 1
        a = p * m
    second_pos = a // p
    smallest_neg = -a
    ans = smallest_neg + second_pos
    noidungcauhoi = "Tính tổng của ước nguyên âm nhỏ nhất của $-%s$ và ước nguyên dương lớn nhất nhỏ hơn $%s$ của $-%s$." % (a, a, a)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Ước nguyên âm nhỏ nhất của $-%s$ là $-%s$.\\\\"
        "Ước nguyên dương lớn nhất nhỏ hơn $%s$ của $-%s$ là $%s : %s = %s$.\\\\"
        "Tổng của hai số đó là: $(-%s) + %s = %s$."
        % (a, a, a, a, a, p, second_pos, a, second_pos, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
