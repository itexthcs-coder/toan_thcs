# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 13:10:00 2024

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

def bt_dang17_p3_b4_c3_ds6(self):
    t0 = Decimal(random.choice(['7.5', '8.2', '9.4', '9.8']))
    r = Decimal(random.choice(['4.5', '5.2', '6.5']))
    h = random.choice([2, 3])
    # ans = t0 + h * (-r) -> e.g. 9.8 - 2*6.5 = -3.2 (4 chars), 9.4 - 3*5.2 = -6.2 (4 chars)
    ans = (t0 + Decimal(h) * (-r)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    while len(fmt_dec(ans)) > 4 or ans >= Decimal('10') or ans <= Decimal('-10'):
        t0 = Decimal('8.2')
        r = Decimal('6.5')
        h = 2
        ans = (t0 + Decimal(h) * (-r)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    ans_str = fmt_dec(ans)
    noidungcauhoi = "Tại chân một ngọn núi, nhiệt độ đo được là $%s^\\circ\\text{C}$. Biết rằng cứ lên cao $1\\text{ km}$ thì nhiệt độ thay đổi $-%s^\\circ\\text{C}$. Hỏi ở độ cao $%s\\text{ km}$ trên đỉnh núi đó, nhiệt độ là bao nhiêu độ C?" % (fmt_dec(t0), fmt_dec(r), h)
    dapan = '\\shortans[0]{$%s$}\n' % ans_str
    delta = (Decimal(h) * (-r)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    loigiai = (
        "Khi lên cao $%s\\text{ km}$, nhiệt độ thay đổi là $%s \\cdot (-%s) = %s^\\circ\\text{C}$.\\\\"
        "Nhiệt độ trên đỉnh núi là: $%s + (%s) = %s^\\circ\\text{C}$."
        % (h, h, fmt_dec(r), fmt_dec(delta), fmt_dec(t0), fmt_dec(delta), ans_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
