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

def bt_dang19_p3_b3_c3_ds6(self):
    big = random.randint(150, 450)
    a = random.randint(45, 120)
    b = random.randint(25, 95)
    c = random.randint(15, 75)
    # Q1: (big + a) - b, Q2: c - (big + d) => sum = (big + a - b) + (c - big - d)
    d = random.randint(20, 80)
    ans = a - b + c - d
    noidungcauhoi = "Một cửa hàng ghi nhận lợi nhuận Quý I là $(%s + %s - %s)$ triệu đồng và lợi nhuận Quý II là $[%s - (%s + %s)]$ triệu đồng (số dương là lãi, số âm là lỗ). Tính tổng lợi nhuận sau hai quý của cửa hàng (đơn vị: triệu đồng)." % (big, a, b, c, big, d)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Tổng lợi nhuận hai quý là:\\\\"
        "$S = (%s + %s - %s) + [%s - (%s + %s)]$.\\\\"
        "Bỏ các dấu ngoặc và nhóm hai số đối nhau:\\\\"
        "$S = %s + %s - %s + %s - %s - %s = (%s - %s) + (%s - %s + %s - %s) = 0 + (%s) = %s$ (triệu đồng)."
        % (big, a, b, c, big, d,
           big, a, b, c, big, d,
           big, big, a, b, c, d, ans, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
