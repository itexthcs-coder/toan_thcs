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

def bt_dang15_p4_b2_c7_ds7(self):
    # Dạng 15: Tìm nghiệm của đa thức bậc hai bằng phương pháp tách hạng tử
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([2, 3])
        r1 = random.choice([1, 2, 3])
        b = 1 - a * r1
        c = -r1

        s_b = '+ %s' % b if b > 0 else '- %s' % abs(b)
        s_c = '- %s' % abs(c)

        noidungcauhoi = ('''Cho đa thức $D(x) = %sx^2 %sx %s$.\\*
Bằng cách tách hạng tử bậc nhất để đưa về dạng tích, hãy tìm tất cả các nghiệm của đa thức $D(x)$.'''
                         % (a, s_b, s_c))

        loigiai = ('''Ta tách hạng tử $%sx = x - %sx$ và biến đổi đa thức $D(x)$ như sau:\\*
$D(x) = %sx^2 + x - %sx - %s$\\*
$D(x) = (%sx^2 + x) - (%sx + %s)$\\*
$D(x) = x(%sx + 1) - %s(%sx + 1)$\\*
$D(x) = (%sx + 1)(x - %s)$.\\*
Cho $D(x) = 0$, ta được $(%sx + 1)(x - %s) = 0$.\\*
Suy ra $%sx + 1 = 0$ hoặc $x - %s = 0$.\\*
- Với $%sx + 1 = 0 \\Rightarrow %sx = -1 \\Rightarrow x = -\\dfrac{1}{%s}$.\\*
- Với $x - %s = 0 \\Rightarrow x = %s$.\\*
Vậy đa thức $D(x)$ có hai nghiệm là $x = -\\dfrac{1}{%s}$ và $x = %s$.'''
                   % (s_b, a * r1,
                      a, a * r1, r1,
                      a, a * r1, r1,
                      a, r1, a,
                      a, r1,
                      a, r1,
                      a, r1,
                      a, a, a,
                      r1, r1,
                      a, r1))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
