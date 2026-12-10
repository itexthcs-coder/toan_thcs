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

def bt_dang1_p4_b2_c7_ds7(self):
    # Dạng 1: Tìm tham số để đa thức có bậc cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = random.choice([2, 3, 4, 5, 6, 7])
        a3 = random.choice([i for i in range(-9, 10) if i != 0])
        a1 = random.choice([i for i in range(-9, 10) if i != 0])
        a0 = random.choice([i for i in range(-12, 13) if i != 0])
        q = random.choice([1, 2, 3, 4])
        m_ans = 2 * k
        n_ans = -q

        s_a3 = '+ %s' % a3 if a3 > 0 else '- %s' % abs(a3)
        s_a1 = '+ %s' % a1 if a1 > 0 else '- %s' % abs(a1)
        s_a0 = '+ %s' % a0 if a0 > 0 else '- %s' % abs(a0)

        noidungcauhoi = ('''Cho đa thức $P(x) = (m - %s)x^4 %sx^3 - %sx^4 + (n + %s)x^2 %sx %s$ (với $m, n$ là các hằng số).\\*
Tìm điều kiện của $m$ và $n$ để đa thức $P(x)$ sau khi thu gọn có bậc bằng $3$ và hệ số của $x^2$ bằng $0$.'''
                         % (k, s_a3, k, q, s_a1, s_a0))

        loigiai = ('''Ta thu gọn đa thức $P(x)$ bằng cách nhóm các hạng tử cùng bậc:\\*
$P(x) = [(m - %s)x^4 - %sx^4] %sx^3 + (n + %s)x^2 %sx %s$\\*
$P(x) = (m - %s)x^4 %sx^3 + (n + %s)x^2 %sx %s$.\\*
Để đa thức $P(x)$ sau khi thu gọn có bậc bằng $3$ thì hạng tử bậc $4$ phải triệt tiêu (vì hệ số của $x^3$ là $%s \\neq 0$), suy ra:\\*
$m - %s = 0 \\Rightarrow m = %s$.\\*
Để hệ số của $x^2$ bằng $0$ thì:\\*
$n + %s = 0 \\Rightarrow n = %s$.\\*
Vậy $m = %s$ và $n = %s$.'''
                   % (k, k, s_a3, q, s_a1, s_a0,
                      m_ans, s_a3, q, s_a1, s_a0,
                      a3,
                      m_ans, m_ans,
                      q, n_ans,
                      m_ans, n_ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
