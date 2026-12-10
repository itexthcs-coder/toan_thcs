# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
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
from fractions import Fraction
from collections import Counter
from random import sample
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
from sympy import simplify, collect
from itertools import combinations
import itertools
from functools import wraps

def bt_dang9_p4_b2_c7_ds7(self):
    # Dạng 9: Chứng minh đa thức vô nghiệm thông qua tách nhóm bình phương
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([1, 2, 3, 4, 5])
        r = random.choice([1, 2, 3, 4, 5, 6])
        b_coef = 2 * k
        c_coef = k * k + r
        dau_x = random.choice(['-', '+'])
        dau_hdt = '-' if dau_x == '-' else '+'

        noidungcauhoi = ('''Cho đa thức $L(x) = x^2 %s %sx + %s$.\\*
Bằng cách tách hạng tử để đưa về dạng tổng của một bình phương và một số dương, hãy chứng tỏ đa thức $L(x)$ không có nghiệm.'''
                         % (dau_x, b_coef, c_coef))

        loigiai = ('''Ta biến đổi đa thức $L(x)$ như sau:\\*
$L(x) = x^2 %s %sx + %s + %s$\\*
$L(x) = (x^2 %s %sx + %s^2) + %s$\\*
$L(x) = (x %s %s)^2 + %s$.\\*
Vì $(x %s %s)^2 \\ge 0$ với mọi giá trị của $x$ và $%s > 0$ nên:\\*
$L(x) = (x %s %s)^2 + %s \\ge %s > 0$ với mọi $x$.\\*
Do đó $L(x) \\neq 0$ với mọi $x$. Vậy đa thức $L(x)$ không có nghiệm.'''
                   % (dau_x, b_coef, k * k, r,
                      dau_x, b_coef, k, r,
                      dau_hdt, k, r,
                      dau_hdt, k, r,
                      dau_hdt, k, r, r))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
