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

def bt_dang12_p3_b3_c3_ds6(self):
    step = random.choice([3, 4])
    k = random.randint(12, 35)
    top = 1 + (2 * k - 1) * step
    # top - (top - step) + ... + (1 + step) - 1 = k * step
    ans = k * step
    expr = "%s - %s + %s - %s + \\dots + %s - 1" % (top, top - step, top - 2 * step, top - 3 * step, 1 + step)
    noidungcauhoi = "Tính tổng $M = %s$ bằng cách đặt dấu ngoặc nhóm từng cặp hai số hạng liên tiếp." % expr
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Dãy số có $%s$ số hạng cách đều $%s$ đơn vị, chia thành $%s$ cặp:\\\\"
        "$M = (%s - %s) + (%s - %s) + \\dots + (%s - 1)$.\\\\"
        "Mỗi cặp đều có giá trị bằng $%s$, nên $M = %s \\cdot %s = %s$."
        % (2 * k, step, k,
           top, top - step, top - 2 * step, top - 3 * step, 1 + step,
           step, k, step, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
