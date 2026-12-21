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

def bt_dang5_p3_b3_c3_ds6(self):
    b = random.randint(10, 45)
    step = random.randint(12, 50)
    a = b + step
    # (a + a+1 + a+2 + a+3 + a+4) - (b + b+1 + b+2 + b+3 + b+4) = 5 * step
    ans = 5 * step
    g1 = "%s + %s + %s + %s + %s" % (a, a + 1, a + 2, a + 3, a + 4)
    g2 = "%s + %s + %s + %s + %s" % (b, b + 1, b + 2, b + 3, b + 4)
    noidungcauhoi = "Tính hợp lí giá trị của biểu thức $D = (%s) - (%s)$." % (g1, g2)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Bỏ dấu ngoặc rồi nhóm từng cặp số hạng tương ứng:\\\\"
        "$D = (%s) - (%s) = (%s - %s) + (%s - %s) + (%s - %s) + (%s - %s) + (%s - %s)$\\\\"
        "$= %s + %s + %s + %s + %s = %s$."
        % (g1, g2,
           a, b, a + 1, b + 1, a + 2, b + 2, a + 3, b + 3, a + 4, b + 4,
           step, step, step, step, step, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
