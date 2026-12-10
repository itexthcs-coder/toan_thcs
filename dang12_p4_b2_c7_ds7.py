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

def bt_dang12_p4_b2_c7_ds7(self):
    # Dạng 12: Chứng minh tính chất nghiệm x = -1 qua quan hệ hệ số và áp dụng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a4 = random.choice([3, 4, 5, 6, 7])
        a2 = random.choice([4, 5, 6, 8, 9])
        a0 = random.choice([-4, -3, -2, 2, 3])
        tong_chan = a4 + a2 + a0
        a3 = random.choice([5, 6, 7, 8, 9, 10])
        a1 = tong_chan - a3

        s_a1 = '+ %s' % a1 if a1 >= 0 else '- %s' % abs(a1)
        s_a0 = '+ %s' % a0 if a0 >= 0 else '- %s' % abs(a0)

        noidungcauhoi = ('''Cho đa thức $P(x) = a_4x^4 + a_3x^3 + a_2x^2 + a_1x + a_0$ thỏa mãn điều kiện $a_4 + a_2 + a_0 = a_3 + a_1$.\\*
a) Chứng minh rằng $x = -1$ là một nghiệm của đa thức $P(x)$.\\*
b) Áp dụng kết quả câu a, hãy chỉ ra ngay một nghiệm của đa thức $T(x) = %sx^4 - %sx^3 + %sx^2 %sx %s$.'''
                         % (a4, a3, a2, s_a1, s_a0))

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Thay $x = -1$ vào đa thức $P(x)$, ta được:\\*
$P(-1) = a_4 \\cdot (-1)^4 + a_3 \\cdot (-1)^3 + a_2 \\cdot (-1)^2 + a_1 \\cdot (-1) + a_0$\\*
$P(-1) = a_4 - a_3 + a_2 - a_1 + a_0 = (a_4 + a_2 + a_0) - (a_3 + a_1)$.\\*
Theo giả thiết $a_4 + a_2 + a_0 = a_3 + a_1$ nên $P(-1) = 0$.\\*
Vậy $x = -1$ là một nghiệm của đa thức $P(x)$.
\\item Xét đa thức $T(x) = %sx^4 - %sx^3 + %sx^2 %sx %s$ có các hệ số:\\*
$a_4 = %s$; $a_3 = -%s$; $a_2 = %s$; $a_1 = %s$; $a_0 = %s$.\\*
Ta thấy $a_4 + a_2 + a_0 = %s + %s + (%s) = %s$ và $a_3 + a_1 = -%s + (%s) = %s$.\\*
Vì $a_4 + a_2 + a_0 = a_3 + a_1$ nên theo câu a, $x = -1$ là một nghiệm của đa thức $T(x)$.
\\end{enumEX}'''
                   % (a4, a3, a2, s_a1, s_a0,
                      a4, a3, a2, a1, a0,
                      a4, a2, a0, tong_chan, a3, a1, tong_chan))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
