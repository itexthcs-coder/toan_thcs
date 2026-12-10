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

def bt_dang14_p4_b2_c7_ds7(self):
    # Dạng 14: Phối hợp phép nhân đơn thức với đa thức và đồng nhất hệ số
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([2, 3, 4])
        p = random.choice([2, 3, 4, 5])
        q = random.choice([2, 3, 4, 5, 6])
        a_ans = random.choice([i for i in range(-5, 6) if i != 0])
        b_ans = random.choice([i for i in range(-6, 7) if i != 0])
        c_ans = random.choice([i for i in range(-9, 10) if i != 0])

        B3 = -k * p + a_ans
        B2 = k * q + b_ans
        B0 = c_ans
        while B3 == 0:
            a_ans = random.choice([i for i in range(-5, 6) if i != 0])
            B3 = -k * p + a_ans

        s_B2 = '+ %s' % B2 if B2 >= 0 else '- %s' % abs(B2)
        s_B0 = '+ %s' % B0 if B0 >= 0 else '- %s' % abs(B0)

        noidungcauhoi = ('''Tìm các số $a, b, c$ sao cho đa thức thu gọn của\\*
$A(x) = (-%sx^2) \\cdot (%sx - %s) + ax^3 + bx^2 + c$\\*
đồng nhất bằng đa thức $B(x) = %sx^3 %sx^2 %s$.'''
                         % (k, p, q, B3, s_B2, s_B0))

        loigiai = ('''Ta thực hiện phép nhân và thu gọn đa thức $A(x)$:\\*
$A(x) = (-%sx^2) \\cdot (%sx) + (-%sx^2) \\cdot (-%s) + ax^3 + bx^2 + c$\\*
$A(x) = -%sx^3 + %sx^2 + ax^3 + bx^2 + c$\\*
$A(x) = (a - %s)x^3 + (b + %s)x^2 + c$.\\*
Để đa thức $A(x)$ đồng nhất bằng đa thức $B(x) = %sx^3 %sx^2 %s$ thì hệ số của các hạng tử cùng bậc phải bằng nhau:\\*
- Hệ số của $x^3$: $a - %s = %s \\Rightarrow a = %s$.\\*
- Hệ số của $x^2$: $b + %s = %s \\Rightarrow b = %s$.\\*
- Hệ số tự do: $c = %s$.\\*
Vậy $a = %s$; $b = %s$ và $c = %s$.'''
                   % (k, p, k, q,
                      k * p, k * q,
                      k * p, k * q,
                      B3, s_B2, s_B0,
                      k * p, B3, a_ans,
                      k * q, B2, b_ans,
                      c_ans,
                      a_ans, b_ans, c_ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
