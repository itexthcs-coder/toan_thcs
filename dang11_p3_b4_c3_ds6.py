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

def bt_dang11_p3_b4_c3_ds6(self):
    negs = sorted(random.sample(range(-12, -1), 3))
    poss = sorted(random.sample(range(2, 12), 2))
    nums = negs + poss
    random.shuffle(nums)
    prods = [nums[i] * nums[j] for i in range(len(nums)) for j in range(i + 1, len(nums))]
    p_max = max(prods)
    p_min = min(prods)
    ans = p_max - p_min
    noidungcauhoi = "Cho tập hợp $A = \\{%s\\}$. Lấy hai số nguyên khác nhau $a, b \\in A$. Hãy tính hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất có thể của tích $a \\cdot b$." % "; ".join(str(v) for v in nums)
    dapan = '\\shortans[0]{$%s$}\n' % ans
    loigiai = (
        "Sắp xếp các phần tử của $A$: $%s$.\\\\"
        "- Tích hai số khác nhau đạt giá trị lớn nhất là $%s$ (chọn hai số cùng dấu có phần số tự nhiên lớn nhất).\\\\"
        "- Tích hai số khác nhau đạt giá trị nhỏ nhất là $%s$ (chọn hai số trái dấu có phần số tự nhiên lớn nhất).\\\\"
        "Hiệu cần tìm là: $%s - (%s) = %s$."
        % ("; ".join(str(v) for v in sorted(nums)), p_max, p_min, p_max, p_min, ans)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
