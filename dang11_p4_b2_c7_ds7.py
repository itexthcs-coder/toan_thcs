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

def bt_dang11_p4_b2_c7_ds7(self):
    # Dạng 11: Tìm tất cả các nghiệm của đa thức bằng phương pháp phân tích nhân tử
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([1, 2, 3])
        k = random.choice([2, 3, 4, 5])
        c_coef = a * (k ** 2)

        str_a = '' if a == 1 else str(a)

        noidungcauhoi = ('''Cho đa thức $S(x) = %sx^3 - %sx$.\\*
Hãy tìm tất cả các nghiệm của đa thức $S(x)$ và cho biết đa thức này có bao nhiêu nghiệm.'''
                         % (str_a, c_coef))

        loigiai = ('''Để tìm nghiệm của đa thức $S(x)$, ta cho $S(x) = 0$:\\*
$%sx^3 - %sx = 0$\\*
$%sx(x^2 - %s) = 0$.\\*
Suy ra $x = 0$ hoặc $x^2 - %s = 0$.\\*
- Với $x^2 - %s = 0 \\Rightarrow x^2 = %s \\Rightarrow x = %s$ hoặc $x = -%s$.\\*
Thử lại: $S(0) = 0$; $S(%s) = %s \\cdot %s^3 - %s \\cdot %s = 0$; $S(-%s) = %s \\cdot (-%s)^3 - %s \\cdot (-%s) = 0$.\\*
Vậy đa thức $S(x)$ có tất cả $3$ nghiệm là $x = 0$; $x = %s$ và $x = -%s$.'''
                   % (str_a, c_coef,
                      str_a, k * k,
                      k * k,
                      k * k, k * k, k, k,
                      k, a, k, c_coef, k, k, a, k, c_coef, k,
                      k, k))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
