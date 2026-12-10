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

def bt_dang2_p4_b2_c7_ds7(self):
    # Dạng 2: Tìm tham số thỏa mãn điều kiện về hệ số cao nhất và hệ số tự do
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        c5 = random.choice([2, 3, 4, 5])
        c3 = random.choice([i for i in range(-8, 9) if i != 0])
        c0 = random.choice([3, 5, 7, 9, 11])
        a_ans = random.choice([i for i in range(-5, 6) if i != 0])
        b_ans = random.choice([i for i in range(-5, 6) if i != 0])

        hs_cn = 2 * a_ans + 1 + c5
        while hs_cn == 0:
            a_ans = random.choice([i for i in range(-5, 6) if i != 0])
            hs_cn = 2 * a_ans + 1 + c5

        hs_td = -2 * b_ans + c0
        s_c3 = '+ %s' % c3 if c3 > 0 else '- %s' % abs(c3)

        noidungcauhoi = ('''Cho đa thức $Q(x) = (2a + 1)x^5 %sx^3 + %sx^5 - 2b + %s$ (với $a, b$ là các hằng số).\\*
Tìm $a$ và $b$ biết rằng $Q(x)$ là đa thức bậc $5$ có hệ số cao nhất bằng $%s$ và hệ số tự do bằng $%s$.'''
                         % (s_c3, c5, c0, hs_cn, hs_td))

        loigiai = ('''Thu gọn và sắp xếp đa thức $Q(x)$ theo lũy thừa giảm dần của biến:\\*
$Q(x) = [(2a + 1)x^5 + %sx^5] %sx^3 + (-2b + %s)$\\*
$Q(x) = (2a + %s)x^5 %sx^3 + (-2b + %s)$.\\*
Vì $Q(x)$ có bậc $5$ và hệ số cao nhất bằng $%s$ nên:\\*
$2a + %s = %s \\Rightarrow 2a = %s \\Rightarrow a = %s$.\\*
Vì hệ số tự do của $Q(x)$ bằng $%s$ nên:\\*
$-2b + %s = %s \\Rightarrow -2b = %s \\Rightarrow b = %s$.\\*
Vậy $a = %s$ và $b = %s$.'''
                   % (c5, s_c3, c0,
                      c5 + 1, s_c3, c0,
                      hs_cn,
                      c5 + 1, hs_cn, hs_cn - (c5 + 1), a_ans,
                      hs_td,
                      c0, hs_td, hs_td - c0, b_ans,
                      a_ans, b_ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
