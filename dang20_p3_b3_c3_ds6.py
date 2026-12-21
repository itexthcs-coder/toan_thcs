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

def bt_dang20_p3_b3_c3_ds6(self):
    p0 = Decimal(random.choice(['5.0', '5.5', '6.0', '6.5', '7.0']))
    a = Decimal(random.choice(['2.4', '2.6', '3.2']))
    b = Decimal(random.choice(['1.5', '1.8', '2.1']))
    c = Decimal(random.choice(['3.2', '3.5', '4.1']))
    d = Decimal(random.choice(['1.2', '1.4', '1.6']))
    ans = (p0 + (a - b) - (c - d)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    while len(fmt_dec(ans)) > 4 or ans >= Decimal('10') or ans <= Decimal('-10'):
        p0 = Decimal('5.0')
        ans = (p0 + (a - b) - (c - d)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    ans_str = fmt_dec(ans)
    noidungcauhoi = "Trong một cuộc thi lập trình, thí sinh bắt đầu với $%s$ điểm. Sau các vòng thi, điểm cộng và trừ được tính theo công thức $D = %s + (%s - %s) - (%s - %s)$. Hỏi điểm chung cuộc của thí sinh là bao nhiêu?" % (fmt_dec(p0), fmt_dec(p0), fmt_dec(a), fmt_dec(b), fmt_dec(c), fmt_dec(d))
    dapan = '\\shortans[0]{$%s$}\n' % ans_str
    g1 = (a - b).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    g2 = (c - d).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    loigiai = (
        "Bỏ dấu ngoặc rồi thực hiện phép tính:\\\\"
        "$D = %s + (%s) - (%s) = %s$ (điểm)."
        % (fmt_dec(p0), fmt_dec(g1), fmt_dec(g2), ans_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
