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

def bt_dang4_p4_b2_c7_ds7(self):
    # Dạng 4: Tìm hệ số chưa biết của đa thức bậc nhất qua hai giá trị cụ thể
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a_ans = random.choice([i for i in range(-6, 7) if i != 0])
        b_ans = random.choice([i for i in range(-8, 9) if i != 0])
        x1 = 1
        x2 = random.choice([-2, -3, 2, 3])
        x3 = random.choice([4, 5, -4])
        y1 = a_ans * x1 + b_ans
        y2 = a_ans * x2 + b_ans
        y3 = a_ans * x3 + b_ans

        noidungcauhoi = ('''Cho đa thức bậc nhất $f(x) = ax + b$ ($a \\neq 0$). Biết rằng $f(%s) = %s$ và $f(%s) = %s$.\\*
Hãy xác định các hệ số $a, b$ và tính giá trị của $f(%s)$.'''
                         % (x1, y1, x2, y2, x3))

        s_b = '+ %s' % b_ans if b_ans > 0 else '- %s' % abs(b_ans)
        loigiai = ('''Vì $f(%s) = %s$ nên thay $x = %s$ vào $f(x)$ ta được: $a \\cdot %s + b = %s \\Rightarrow a + b = %s$ (1).\\*
Vì $f(%s) = %s$ nên thay $x = %s$ vào $f(x)$ ta được: $a \\cdot (%s) + b = %s \\Rightarrow %sa + b = %s$ (2).\\*
Lấy (1) trừ (2) theo từng vế ta được:\\*
$(a + b) - (%sa + b) = %s - (%s) \\Rightarrow %sa = %s \\Rightarrow a = %s$ (thỏa mãn $a \\neq 0$).\\*
Thay $a = %s$ vào (1) ta được: $%s + b = %s \\Rightarrow b = %s$.\\*
Vậy đa thức cần tìm là $f(x) = %sx %s$.\\*
Khi đó, giá trị của $f(%s)$ là: $f(%s) = %s \\cdot (%s) %s = %s$.'''
                   % (x1, y1, x1, x1, y1, y1,
                      x2, y2, x2, x2, y2, x2, y2,
                      x2, y1, y2, 1 - x2, y1 - y2, a_ans,
                      a_ans, a_ans, y1, b_ans,
                      a_ans, s_b,
                      x3, x3, a_ans, x3, s_b, y3))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
