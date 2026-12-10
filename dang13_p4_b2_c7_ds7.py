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

def bt_dang13_p4_b2_c7_ds7(self):
    # Dạng 13: Tính tổng các hệ số và tìm hệ số tự do bằng cách chọn giá trị biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p = random.choice([2, 3, 4])
        q = random.choice([1, 2, 3, 5])
        while p == q:
            q = random.choice([1, 2, 3, 5])
        dau = random.choice(['-', '+'])
        val_1 = (p + q) ** 4 if dau == '+' else (p - q) ** 4
        val_0 = (q ** 4) if dau == '+' else ((-q) ** 4)

        noidungcauhoi = ('''Cho đa thức $F(x) = (%sx %s %s)^4$ khi khai triển và thu gọn có dạng $F(x) = a_4x^4 + a_3x^3 + a_2x^2 + a_1x + a_0$.\\*
Không cần khai triển đa thức, hãy tính tổng các hệ số $S = a_4 + a_3 + a_2 + a_1 + a_0$ và tìm hệ số tự do $a_0$.'''
                         % (p, dau, q))

        loigiai = ('''- Để tính tổng các hệ số $S = a_4 + a_3 + a_2 + a_1 + a_0$, ta tính giá trị của đa thức $F(x)$ tại $x = 1$:\\*
$F(1) = a_4 \\cdot 1^4 + a_3 \\cdot 1^3 + a_2 \\cdot 1^2 + a_1 \\cdot 1 + a_0 = a_4 + a_3 + a_2 + a_1 + a_0 = S$.\\*
Mặt khác, thay $x = 1$ vào biểu thức ban đầu của $F(x)$, ta được:\\*
$F(1) = (%s \\cdot 1 %s %s)^4 = (%s)^4 = %s$.\\*
Vậy tổng các hệ số $S = %s$.\\*
- Để tìm hệ số tự do $a_0$, ta tính giá trị của đa thức $F(x)$ tại $x = 0$:\\*
$F(0) = a_4 \\cdot 0^4 + a_3 \\cdot 0^3 + a_2 \\cdot 0^2 + a_1 \\cdot 0 + a_0 = a_0$.\\*
Mặt khác, thay $x = 0$ vào biểu thức ban đầu của $F(x)$, ta được:\\*
$F(0) = (%s \\cdot 0 %s %s)^4 = (%s%s)^4 = %s$.\\*
Vậy hệ số tự do $a_0 = %s$.'''
                   % (p, dau, q, p + q if dau == '+' else p - q, val_1,
                      val_1,
                      p, dau, q, '' if dau == '+' else '-', q, val_0,
                      val_0))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
