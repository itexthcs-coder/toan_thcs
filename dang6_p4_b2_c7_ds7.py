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

def bt_dang6_p4_b2_c7_ds7(self):
    # Dạng 6: Tìm tham số để đa thức nhận một giá trị cho trước làm nghiệm
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a3 = random.choice([2, 3, 4])
        a1 = random.choice([3, 5, 7])
        x0 = 2
        m_ans = random.choice([2, 3, 4, 5, 6])
        a0 = a3 * (x0 ** 3) - m_ans * (x0 ** 2) + a1 * x0
        val_m1 = a3 * ((-1) ** 3) - m_ans * ((-1) ** 2) + a1 * (-1) - a0

        noidungcauhoi = ('''Cho đa thức $M(x) = %sx^3 - mx^2 + %sx - %s$ (với $m$ là tham số).\\*
a) Tìm giá trị của tham số $m$ để $x = %s$ là một nghiệm của đa thức $M(x)$.\\*
b) Với giá trị $m$ vừa tìm được ở câu a, hãy kiểm tra xem $x = -1$ có phải là nghiệm của đa thức $M(x)$ hay không.'''
                         % (a3, a1, a0, x0))

        kl_b = 'là nghiệm' if val_m1 == 0 else 'không phải là nghiệm'
        dau_ss = '= 0' if val_m1 == 0 else '\\neq 0'

        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Vì $x = %s$ là một nghiệm của đa thức $M(x)$ nên $M(%s) = 0$.\\*
Ta có: $M(%s) = %s \\cdot %s^3 - m \\cdot %s^2 + %s \\cdot %s - %s = 0$\\*
$\\Rightarrow %s - 4m + %s - %s = 0$\\*
$\\Rightarrow %s - 4m = 0 \\Rightarrow 4m = %s \\Rightarrow m = %s$.\\*
Vậy $m = %s$.
\\item Với $m = %s$, ta có đa thức $M(x) = %sx^3 - %sx^2 + %sx - %s$.\\*
Thay $x = -1$ vào $M(x)$ ta được:\\*
$M(-1) = %s \\cdot (-1)^3 - %s \\cdot (-1)^2 + %s \\cdot (-1) - %s = %s - %s - %s - %s = %s %s$.\\*
Vậy $x = -1$ %s của đa thức $M(x)$.
\\end{enumEX}'''
                   % (x0, x0,
                      x0, a3, x0, x0, a1, x0, a0,
                      a3 * 8, a1 * 2, a0,
                      a3 * 8 + a1 * 2 - a0, 4 * m_ans, m_ans,
                      m_ans,
                      m_ans, a3, m_ans, a1, a0,
                      a3, m_ans, a1, a0, -a3, m_ans, a1, a0, val_m1, dau_ss,
                      kl_b))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
