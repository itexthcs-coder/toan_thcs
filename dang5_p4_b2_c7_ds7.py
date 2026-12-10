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

def bt_dang5_p4_b2_c7_ds7(self):
    # Dạng 5: Xác định tam thức bậc hai qua bảng giá trị đặc biệt
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a_ans = random.choice([1, 2, 3])
        r1 = random.choice([1, 2, 3])
        r2 = random.choice([2, 3, 4])
        while r1 == r2:
            r2 = random.choice([2, 3, 4])
        b_ans = -a_ans * (r1 + r2)
        c_ans = a_ans * r1 * r2

        g0 = c_ans
        g1 = a_ans + b_ans + c_ans
        gm1 = a_ans - b_ans + c_ans

        noidungcauhoi = ('''Cho đa thức $g(x) = ax^2 + bx + c$ ($a \\neq 0$) có bảng giá trị tại một số điểm như sau:\\*
\\begin{center}
\\begin{tabular}{|c|c|c|c|}
\\hline
$x$ & $-1$ & $0$ & $1$ \\\\
\\hline
$g(x)$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Hãy tìm các hệ số $a, b, c$ của đa thức $g(x)$ và chứng tỏ $x = %s$ là một nghiệm của đa thức đó.'''
                         % (gm1, g0, g1, r1))

        s_b = '+ %s' % b_ans if b_ans > 0 else '- %s' % abs(b_ans)
        s_c = '+ %s' % c_ans if c_ans > 0 else '- %s' % abs(c_ans)

        loigiai = ('''Từ bảng giá trị đã cho, ta có:\\*
- Tại $x = 0$: $g(0) = a \\cdot 0^2 + b \\cdot 0 + c = %s \\Rightarrow c = %s$.\\*
- Tại $x = 1$: $g(1) = a + b + %s = %s \\Rightarrow a + b = %s$ (1).\\*
- Tại $x = -1$: $g(-1) = a - b + %s = %s \\Rightarrow a - b = %s$ (2).\\*
Cộng vế theo vế của (1) và (2) ta được: $2a = %s \\Rightarrow a = %s$ (thỏa mãn $a \\neq 0$).\\*
Thay $a = %s$ vào (1) ta được: $%s + b = %s \\Rightarrow b = %s$.\\*
Vậy đa thức cần tìm là $g(x) = %sx^2 %sx %s$.\\*
Thay $x = %s$ vào $g(x)$ ta có: $g(%s) = %s \\cdot %s^2 %s \\cdot %s %s = %s - %s + %s = 0$.\\*
Vậy $x = %s$ là một nghiệm của đa thức $g(x)$.'''
                   % (g0, c_ans,
                      c_ans, g1, g1 - c_ans,
                      c_ans, gm1, gm1 - c_ans,
                      2 * a_ans, a_ans,
                      a_ans, a_ans, g1 - c_ans, b_ans,
                      a_ans, s_b, s_c,
                      r1, r1, a_ans, r1, s_b, r1, s_c, a_ans * r1 * r1, abs(b_ans) * r1, c_ans,
                      r1))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
