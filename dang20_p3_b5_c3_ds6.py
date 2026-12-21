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

def bt_dang20_p3_b5_c3_ds6(self):
    t1 = Decimal(random.choice(['4.5', '5.5', '6.5', '7.5']))
    h = random.choice([4, 5, 6])
    rate = Decimal(random.choice(['1.5', '2.5', '3.5', '2.2']))
    t2 = (t1 - Decimal(h) * rate).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    ans = (-rate).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    ans_str = fmt_dec(ans)
    noidungcauhoi = "Nhiệt độ ban đầu tại một đỉnh núi là $%s^\\circ\\text{C}$. Sau $%s$ giờ liên tiếp nhiệt độ hạ đều đặn, nhiệt độ đo được là $%s^\\circ\\text{C}$. Hỏi trung bình mỗi giờ nhiệt độ thay đổi bao nhiêu độ C?" % (fmt_dec(t1), h, fmt_dec(t2))
    dapan = '\\shortans[0]{$%s$}\n' % ans_str
    delta = (t2 - t1).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    loigiai = (
        "Tổng độ biến thiên nhiệt độ sau $%s$ giờ là: $(%s) - %s = %s^\\circ\\text{C}$.\\\\"
        "Trung bình mỗi giờ nhiệt độ thay đổi: $(%s) : %s = %s^\\circ\\text{C}$."
        % (h, fmt_dec(t2), fmt_dec(t1), fmt_dec(delta), fmt_dec(delta), h, ans_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
